try:
    import requests
    _HAS_REQUESTS = True
except Exception:
    requests = None
    _HAS_REQUESTS = False

BASE_URL = "http://localhost:9000"


def get_account_summary():
    if _HAS_REQUESTS:
        response = requests.get(f"{BASE_URL}/accounts/summary")
        return response.json()
    # Fallback sample data for environments without requests
    return {
        "balance": 85000,
        "salary_date": "2026-05-31",
        "upcoming_bills": [
            {"name": "Rent", "amount": 25000},
            {"name": "EMI", "amount": 12000},
            {"name": "Electricity", "amount": 3500}
        ],
        "credit_card_due": 18000,
        "savings_account_interest": 3.5
    }


def transfer_money(amount, target):
    if _HAS_REQUESTS:
        response = requests.post(
            f"{BASE_URL}/transfer",
            params={"amount": amount, "target": target}
        )
        return response.json()
    return {"status": "mocked", "message": f"(mock) Transferred ₹{amount} to {target}"}


def pay_bill(name, amount):
    if _HAS_REQUESTS:
        response = requests.post(
            f"{BASE_URL}/pay-bill",
            params={"name": name, "amount": amount}
        )
        return response.json()
    return {"status": "mocked", "message": f"(mock) Paid {name} bill of ₹{amount}"}