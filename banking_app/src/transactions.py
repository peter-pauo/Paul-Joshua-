def deposit(user, amount):
    if amount > 0:
        user.balance += amount
        print(f"Successfully deposited ₦{amount:.2f}. New balance: ₦{user.balance:.2f}")
    else:
        print("Invalid deposit amount.")

def withdraw(user, amount):
    if 0 < amount <= user.balance:
        user.balance -= amount
        print(f"Successfully withdrew ₦{amount:.2f}. New balance: ₦{user.balance:.2f}")
    else:
        print("Invalid withdrawal amount or insufficient funds.")

def transfer(sender, receiver, amount):
    if 0 < amount <= sender.balance:
        sender.balance -= amount
        receiver.balance += amount
        print(f"Successfully transferred ₦{amount:.2f} to {receiver.name}.")
        print(f"Your new balance: ₦{sender.balance:.2f}")
    else:
        print("Invalid transfer amount or insufficient funds.")

def pay_bill(user, biller, amount):
    """Handles the logic for paying a bill."""
    if 0 < amount <= user.balance:
        user.balance -= amount
        print(f"Successfully paid ₦{amount:.2f} to {biller['name']}.")
        print(f"Your new balance: ₦{user.balance:.2f}")
    else:
        print("Invalid payment amount or insufficient funds.")

def mobile_payment(user, merchant_name, amount):
    """Simulates a mobile payment to a merchant."""
    if 0 < amount <= user.balance:
        user.balance -= amount
        print(f"Successfully paid ₦{amount:.2f} to {merchant_name}.")
        print(f"Your new balance: ₦{user.balance:.2f}")
    else:
        print("Invalid payment amount or insufficient funds.")