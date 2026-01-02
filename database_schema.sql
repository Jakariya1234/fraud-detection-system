CREATE TABLE transactions (
    id SERIAL PRIMARY KEY,
    amount FLOAT,
    location TEXT,
    is_fraud BOOLEAN,
    created_at TIMESTAMP DEFAULT NOW()
);
