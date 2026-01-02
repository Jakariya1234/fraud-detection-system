from fastapi import FastAPI
from database import get_connection
from fraud import detect_fraud

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Fraud Detection System Running"}

@app.post("/transaction")
def create_transaction(amount: float, location: str):
    fraud = detect_fraud(amount)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO transactions (amount, location, is_fraud) VALUES (%s,%s,%s)",
        (amount, location, fraud)
    )
    conn.commit()
    cur.close()
    conn.close()
    return {"fraud": fraud}
