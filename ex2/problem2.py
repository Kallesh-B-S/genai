import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("bank_logger")

def process_transactions(transactions):
    balance = 0
    summary = {"total_deposits": 0, "total_withdrawals": 0}

    for t in transactions:
        try:
            if t["type"] == "deposit":
                if t["amount"] <= 0:
                    raise ValueError("Deposit must be positive!")
                balance += t["amount"]
                summary["total_deposits"] += t["amount"]
                logger.info(f"Deposited ${t['amount']}. Balance: ${balance}")

            elif t["type"] == "withdraw":
                if t["amount"] <= 0:
                    raise ValueError("Withdrawal must be positive!")
                if t["amount"] > balance:
                    raise ValueError("Insufficient funds!")
                balance -= t["amount"]
                summary["total_withdrawals"] += t["amount"]
                logger.info(f"Withdrew ${t['amount']}. Balance: ${balance}")

        except ValueError as e:
            logger.error(f"Transaction error: {e}")

    return balance, summary

# Example usage
transactions = [
    {"type": "deposit", "amount": 100},
    {"type": "withdraw", "amount": 50},
    {"type": "deposit", "amount": 200},
    {"type": "withdraw", "amount": 500},  # Should trigger error
]

final_balance, summary = process_transactions(transactions)
print("Final Balance:", final_balance)
print("Summary:", summary)