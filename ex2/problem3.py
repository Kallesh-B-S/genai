import numpy as np
import logging

# ----------------------------
# Logging Configuration
# ----------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("bank_logger")

# ----------------------------
# BankAccount Class (OOP)
# ----------------------------
class BankAccount:
    def __init__(self, account_id, account_name, balance=0.0, is_active=True):
        # account_id as tuple (int, str)
        self.account_id = (account_id, account_name)
        self.balance = float(balance)
        self.is_active = is_active
        self.transactions = []  # list to track transactions

    # Deposit method
    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive!")
            self.balance += amount
            self.transactions.append({"type": "deposit", "amount": amount})
            logger.info(f"Deposited ${amount} to {self.account_id}. Balance: ${self.balance}")
        except ValueError as e:
            logger.error(f"Deposit failed for {self.account_id}: {e}")

    # Withdraw method
    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive!")
            if amount > self.balance:
                raise ValueError("Insufficient funds!")
            self.balance -= amount
            self.transactions.append({"type": "withdraw", "amount": amount})
            logger.info(f"Withdrew ${amount} from {self.account_id}. Balance: ${self.balance}")
        except ValueError as e:
            logger.error(f"Withdrawal failed for {self.account_id}: {e}")

    # Check balance
    def check_balance(self):
        print(f"{self.account_id} Balance: ${self.balance}")

    # Account summary
    def account_summary(self):
        return {
            "account_id": self.account_id,
            "balance": self.balance,
            "is_active": self.is_active,
            "total_deposits": sum(t["amount"] for t in self.transactions if t["type"]=="deposit"),
            "total_withdrawals": sum(t["amount"] for t in self.transactions if t["type"]=="withdraw"),
            "transactions_count": len(self.transactions)
        }

# ----------------------------
# Analytics Functions
# ----------------------------
def banking_analytics(accounts):
    balances = np.array([acc.balance for acc in accounts])
    total_deposits = np.array([sum(t["amount"] for t in acc.transactions if t["type"]=="deposit") for acc in accounts])
    total_withdrawals = np.array([sum(t["amount"] for t in acc.transactions if t["type"]=="withdraw") for acc in accounts])

    avg_balance = np.mean(balances)
    logger.info(f"Average Balance across accounts: ${avg_balance:.2f}")

    # Flag high-risk accounts: balance < 50 AND total withdrawals > 500
    high_risk_accounts = []
    for acc, bal, wd in zip(accounts, balances, total_withdrawals):
        if bal < 50 and wd > 500:
            high_risk_accounts.append(acc.account_id)
    logger.info(f"High-risk accounts: {high_risk_accounts}")

    # Predict negative balance in next 3 transactions (simple avg withdraw method)
    likely_negative = []
    for acc in accounts:
        avg_withdraw = np.mean([t["amount"] for t in acc.transactions if t["type"]=="withdraw"] or [0])
        predicted_balance = acc.balance - 3 * avg_withdraw
        if predicted_balance < 0:
            likely_negative.append(acc.account_id)
    logger.info(f"Accounts likely to go negative: {likely_negative}")

    return avg_balance, high_risk_accounts, likely_negative

# ----------------------------
# Create Accounts (Sample Data)
# ----------------------------
unique_ids = set()
accounts = []

def create_account(account_id, name, balance):
    if account_id in unique_ids:
        logger.error(f"Account ID {account_id} already exists!")
        return None
    unique_ids.add(account_id)
    acc = BankAccount(account_id, name, balance)
    accounts.append(acc)
    return acc

# Sample accounts
acc1 = create_account(1001, "Alice", 500)
acc2 = create_account(1002, "Bob", 40)
acc3 = create_account(1003, "Charlie", 1000)

# ----------------------------
# Sample Transactions
# ----------------------------
acc1.deposit(200)
acc1.withdraw(100)
acc2.deposit(50)
acc2.withdraw(120)  # Should trigger insufficient funds
acc3.withdraw(900)
acc3.withdraw(50)
acc1.withdraw(700)  # Should trigger insufficient funds
acc2.deposit(200)
acc2.withdraw(100)
acc3.deposit(300)

# ----------------------------
# Check Balances
# ----------------------------
for acc in accounts:
    acc.check_balance()
    print(acc.account_summary())

# ----------------------------
# Run Analytics
# ----------------------------
avg_balance, high_risk_accounts, likely_negative = banking_analytics(accounts)
print("\nAnalytics Summary:")
print(f"Average Balance: ${avg_balance:.2f}")
print(f"High-Risk Accounts: {high_risk_accounts}")
print(f"Accounts Likely to Go Negative: {likely_negative}")