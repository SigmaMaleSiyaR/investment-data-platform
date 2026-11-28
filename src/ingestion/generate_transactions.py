import random
import csv
from datetime import datetime, timedelta

random.seed(42)

NUM_INVESTORS = 25
NUM_INVESTMENTS = 15
NUM_TRANSACTIONS = 1000
END_DATE = datetime(2026, 11, 28)
AMOUNT_RANGES = {
    1: (10000, 500000),   # Contribution
    2: (5000, 300000),    # Distribution
    3: (500, 25000),      # Tax
}

TRANSACTION_TYPE_IDS = [1, 2, 3]

def generate_transaction(i):

    investor_id = random.randint(1, NUM_INVESTORS)
    investment_id = random.randint(1, NUM_INVESTMENTS)
    transaction_type_id = random.choice(TRANSACTION_TYPE_IDS)

    low, high = AMOUNT_RANGES[transaction_type_id]
    amount = round(random.uniform(low, high), 2)

    days_ago = random.randint(0, 730)
    transaction_date = (END_DATE - timedelta(days=days_ago)).strftime("%Y-%m-%d")

    return {
        "transaction_id": f"TXN{i:06d}",
        "investor_id": f"INV{investor_id:03d}",
        "investment_id": f"IVT{investment_id:03d}",
        "transaction_type_id": transaction_type_id,
        "transaction_date": transaction_date,
        "amount": amount
    }


def write_transactions(rows, path):
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows = [
        generate_transaction(i)
        for i in range(1, NUM_TRANSACTIONS + 1)
    ]

    write_transactions(rows, "data/raw/transactions.csv")


if __name__ == "__main__":
    main()