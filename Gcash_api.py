from fastapi import FastAPI, HTTPException
from typing import Optional
import uvicorn

app = FastAPI(title="GCash Payments API", version="1.0.0")

# Mock GCash payments database
gcash_payments_db = {
    "pmt001": {
        "amount": 1500.00,
        "merchant": "Jollibee",
        "customer": "Maria Santos",
        "method": "GCash",
        "status": "Success",
        "reference_number": "GC202409170001",
        "timestamp": "2024-09-17T10:30:00Z",
        "fee": 0.00
    },
    "pmt002": {
        "amount": 2500.50,
        "merchant": "SM Supermarket",
        "customer": "Juan dela Cruz",
        "method": "GCash",
        "status": "Processing",
        "reference_number": "GC202409170002",
        "timestamp": "2024-09-17T11:15:30Z",
        "fee": 5.00
    },
    "pmt003": {
        "amount": 850.75,
        "merchant": "Grab Philippines",
        "customer": "Ana Reyes",
        "method": "GCash",
        "status": "Pending",
        "reference_number": "GC202409170003",
        "timestamp": "2024-09-17T12:00:15Z",
        "fee": 2.50
    },
    "pmt004": {
        "amount": 3200.00,
        "merchant": "Shopee Philippines",
        "customer": "Roberto Garcia",
        "method": "GCash",
        "status": "Failed",
        "reference_number": "GC202409170004",
        "timestamp": "2024-09-17T13:45:22Z",
        "fee": 0.00,
        "error_message": "Insufficient funds"
    },
    "pmt005": {
        "amount": 750.25,
        "merchant": "Mercury Drug",
        "customer": "Lisa Gonzales",
        "method": "GCash",
        "status": "Success",
        "reference_number": "GC202409170005",
        "timestamp": "2024-09-17T14:20:10Z",
        "fee": 1.50
    }
}

@app.get("/")
def root():
    return {"message": "GCash Payments API", "version": "1.0.0"}

@app.get("/payments")
def get_all_payments():
    """Get all GCash payments"""
    return list(gcash_payments_db.values())

@app.get("/payments/{payment_id}")
def get_payment(payment_id: str):
    """Get a specific GCash payment by ID"""
    if payment_id not in gcash_payments_db:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    return {
        "id": payment_id,
        **gcash_payments_db[payment_id]
    }

@app.get("/payments/status/{status}")
def get_payments_by_status(status: str):
    """Get payments by status (Success, Processing, Pending, Failed)"""
    filtered_payments = []
    for payment_id, payment_data in gcash_payments_db.items():
        if payment_data["status"].lower() == status.lower():
            filtered_payments.append({
                "id": payment_id,
                **payment_data
            })
    
    if not filtered_payments:
        raise HTTPException(status_code=404, detail=f"No payments found with status: {status}")
    
    return filtered_payments

@app.get("/payments/merchant/{merchant_name}")
def get_payments_by_merchant(merchant_name: str):
    """Get payments by merchant name"""
    filtered_payments = []
    for payment_id, payment_data in gcash_payments_db.items():
        if merchant_name.lower() in payment_data["merchant"].lower():
            filtered_payments.append({
                "id": payment_id,
                **payment_data
            })
    
    if not filtered_payments:
        raise HTTPException(status_code=404, detail=f"No payments found for merchant: {merchant_name}")
    
    return filtered_payments

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
