from services.cashflow_optimizer import parse_guardrails, generate_plan


def test_parse_keep_liquid():
    prompt = "Optimize my finances till salary date. Keep ₹30k liquid and invest the rest"
    g = parse_guardrails(prompt)
    assert g['min_liquid'] == 30000
    assert g['until_date'] == 'salary_date'


def test_afford_query():
    prompt = "Can I afford a Goa vacation next month?"
    g = parse_guardrails(prompt)
    assert g['afford_query'] is not None


def test_generate_plan_basic():
    customer = {
        'balance': 85000,
        'upcoming_bills': [{'name': 'Rent', 'amount': 25000}, {'name': 'EMI', 'amount': 12000}],
        'credit_card_due': 18000
    }
    guard = {'min_liquid': 30000, 'reduce_debt': True, 'afford_query': None}
    plan = generate_plan(customer, guard)
    assert 'recommendation_text' in plan
    assert isinstance(plan['actions'], list)
