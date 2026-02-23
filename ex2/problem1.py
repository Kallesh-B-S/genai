class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        try:
            if amount > self.balance:
                raise ValueError("Insufficient funds!")
            self.balance -= amount
            print(f"Withdrew ${amount}. Remaining balance: ${self.balance}")
        except ValueError as e:
            print(f"Error: {e}")

    def check_balance(self):
        print(f"{self.account_holder}'s balance: ${self.balance}")


# Example usage
account = BankAccount("Alice", 100)
account.deposit(50)
account.withdraw(30)
account.withdraw(150)
account.check_balance()