import re
from datetime import datetime
from typing import Dict, Any

DEFAULT_VACATION_COST = 30000


def _parse_amount(text: str):
    # find patterns like ₹30k, Rs 30k, 30000
    m = re.search(r'[₹Rs\s]*([0-9,.]+)\s*(k|K)?', text)
    if not m:
        return None
    num = m.group(1).replace(',', '')
    try:
        val = float(num)
    except ValueError:
        return None
    if m.group(2):
        val = val * 1000
    return val


def parse_guardrails(prompt: str) -> Dict[str, Any]:
    """Extract simple guardrails from a user's prompt.

    Returns a dict with keys: min_liquid (float|None), until_date (str|None),
    reduce_debt (bool), allow_execute (bool), afford_query (dict|None)
    """
    text = prompt or ""
    min_liquid = None
    # look for "Keep ₹30k liquid" or similar
    keep_match = re.search(r'keep\s+[₹Rs\s]*([0-9,\.]+)\s*(k|K)?\s*liquid', text, re.I)
    if keep_match:
        num = keep_match.group(1).replace(',', '')
        min_liquid = float(num) * (1000 if keep_match.group(2) else 1)

    # reduce debt
    reduce_debt = bool(re.search(r'reduc(e|ing)\s+debt|reduce\s+my\s+debt|pay\s+down\s+debt', text, re.I))

    # execute automatically? require explicit words
    allow_execute = bool(re.search(r'execute|auto-?execute|do\s+it|go\s+ahead|please\s+transfer', text, re.I))

    # until salary or date
    until_date = None
    if re.search(r'till\s+salary|until\s+salary|till\s+my\s+salary', text, re.I):
        until_date = 'salary_date'
    else:
        # try to find a date like next month, or explicit yyyy-mm-dd
        dmatch = re.search(r'(\d{4}-\d{2}-\d{2})', text)
        if dmatch:
            until_date = dmatch.group(1)

    # afford query
    afford = None
    if re.search(r'can i afford', text, re.I):
        # try to capture item and optional amount
        item_match = re.search(r'can i afford (a|an)?\s*([\w\s]+?)(?: next| next month| this month|\?| for| cost| costing)?', text, re.I)
        item = item_match.group(2).strip() if item_match else 'that'
        amt = _parse_amount(text)
        if not amt:
            # default estimate for common items
            if 'goa' in text.lower():
                amt = DEFAULT_VACATION_COST
        afford = {"item": item, "estimated_cost": amt}

    return {
        "min_liquid": min_liquid,
        "until_date": until_date,
        "reduce_debt": reduce_debt,
        "allow_execute": allow_execute,
        "afford_query": afford
    }


def generate_plan(customer_data: Dict[str, Any], guardrails: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a simple plan and list of actions based on customer data and guardrails.

    The plan is heuristic-based and intentionally conservative.
    """
    balance = customer_data.get('balance', 0)
    upcoming = sum(b.get('amount', 0) for b in customer_data.get('upcoming_bills', []))
    credit_due = customer_data.get('credit_card_due', 0)

    min_liquid = guardrails.get('min_liquid') or 0

    # projected available after bills
    projected_after_bills = balance - upcoming - credit_due

    # Ensure min_liquid is retained
    investable = max(0, projected_after_bills - min_liquid)
    actions = []

    recommendation = []
    recommendation.append(f"Current balance: ₹{balance:.0f}")
    recommendation.append(f"Upcoming bills total: ₹{upcoming:.0f}")
    recommendation.append(f"Credit card due: ₹{credit_due:.0f}")
    recommendation.append(f"Minimum liquid to keep: ₹{min_liquid:.0f}")

    if investable > 0:
        invest_amount = investable
        recommendation.append(f"You have ~₹{invest_amount:.0f} available to invest or pay down debt while keeping ₹{min_liquid:.0f} liquid.")
        # If user wants to reduce debt, suggest paying credit card first
        if guardrails.get('reduce_debt') and credit_due > 0:
            pay = min(invest_amount, credit_due)
            actions.append({"action": "pay_bill", "name": "Credit Card", "amount": pay})
            invest_amount -= pay
            recommendation.append(f"Suggested: pay ₹{pay:.0f} towards credit card to reduce interest burden.")
        if invest_amount > 0:
            actions.append({"action": "transfer", "target": "savings_investment", "amount": invest_amount})
            recommendation.append(f"Suggested: transfer ₹{invest_amount:.0f} to investments/savings for higher returns.")
    else:
        shortfall = -investable
        recommendation.append(f"Projected shortfall of ₹{shortfall:.0f} after bills and minimum liquidity. Consider delaying discretionary spends or arranging short-term credit.")

    # Affordability check
    afford = guardrails.get('afford_query')
    afford_result = None
    if afford:
        cost = afford.get('estimated_cost') or DEFAULT_VACATION_COST
        can_afford = (balance - upcoming - min_liquid) >= cost
        afford_result = {"item": afford.get('item'), "estimated_cost": cost, "can_afford": can_afford}
        recommendation.append(f"Affordability check for {afford.get('item')}: {'Yes' if can_afford else 'No'} (needs ₹{cost:.0f})")

    return {
        "recommendation_text": '\n'.join(recommendation),
        "actions": actions,
        "affordability": afford_result,
        "summary": {
            "balance": balance,
            "upcoming_bills": upcoming,
            "credit_due": credit_due,
            "investable": max(0, investable)
        }
    }
