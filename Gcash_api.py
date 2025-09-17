from fastapi import FastAPI

app = FastAPI()

# Predefined mock payments
payments_db = {
    "pmt001": {
        "amount": 150,
        "merchant": "McDonalds",
        "customer": "John Doe",
        "method": "GCash",
        "status": "Success"
    },
    "pmt002": {
        "amount": 250,
        "merchant": "Starbucks",
        "customer": "Jane Smith",
        "method": "GCash",
        "status": "Processing"
    },
    "pmt003": {
        "amount": 500,
        "merchant": "Lazada",
        "customer": "Carlos Reyes",
        "method": "GCash",
        "status": "Pending"
    }
}

@app.get("/payments/{payment_id}")
def get_payment(payment_id: str):
    if payment_id not in payments_db:
        return {"error": "Payment not found"}
    return {"payment_id": payment_id, **payments_db[payment_id]}
