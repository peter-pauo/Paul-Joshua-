import random

class User:
    def __init__(self, name):
        self.name = name
        self.account_number = self._generate_account_number()
        self.balance = 100000.0

    def _generate_account_number(self):
        return ''.join([str(random.randint(0, 9)) for _ in range(10)])

    def show_details(self):
        print("Account Details:")
        print(f"  Name: {self.name}")
        print(f"  Account Number: {self.account_number}")
        print(f"  Balance: ₦{self.balance:.2f}")