import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="fraud_db",
        user="postgres",
        password="password"
    )
