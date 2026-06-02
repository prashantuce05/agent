from fastapi import FastAPI

app = FastAPI()

customer_data = {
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

@app.get("/accounts/summary")
def get_summary():
    return customer_data

@app.post("/transfer")
def transfer(amount: float, target: str):
    return {
        "status": "success",
        "message": f"Transferred ₹{amount} to {target}"
    }

@app.post("/pay-bill")
def pay_bill(name: str, amount: float):
    return {
        "status": "success",
        "message": f"Paid {name} bill of ₹{amount}"
    }
from fastapi import FastAPI

app = FastAPI()

customer_data = {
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

@app.get("/accounts/summary")
def get_summary():
    return customer_data

@app.post("/transfer")
def transfer(amount: float, target: str):
    return {
        "status": "success",
        "message": f"Transferred ₹{amount} to {target}"
    }

@app.post("/pay-bill")
def pay_bill(name: str, amount: float):
    return {
        "status": "success",
        "message": f"Paid {name} bill of ₹{amount}"
    }