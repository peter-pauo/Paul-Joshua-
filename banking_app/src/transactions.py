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