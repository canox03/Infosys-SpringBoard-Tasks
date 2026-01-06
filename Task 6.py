# Transaction Fraud Detector

transactions = [
    {"id": 1, "amount": 500, "location": "Chennai"},
    {"id": 2, "amount": 45000, "location": "Delhi"},
    {"id": 3, "amount": 52000, "location": "Chennai"},
    {"id": 4, "amount": 200, "location": "Coimbatore"}
]

def detect_fraud(transactions):
    suspicious = []
    previous_location = None

    for tx in transactions:
        # Rule 1: Amount greater than 50,000
        if tx["amount"] > 50000:
            suspicious.append({**tx, "reason": "High amount"})

        # Rule 2: Location changes within short time (simulated)
        if previous_location and tx["location"] != previous_location:
            suspicious.append({**tx, "reason": "Location changed quickly"})

        previous_location = tx["location"]

    return suspicious


# Run fraud detection
suspicious_transactions = detect_fraud(transactions)

# Output result
print("Suspicious Transactions:")
for tx in suspicious_transactions:
    print(tx)
