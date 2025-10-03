from user import User
import transactions
import data_manager

users = data_manager.load_data()

def create_account():
    name = input("Enter your name: ")
    user = User(name)
    users[user.account_number] = user
    print("Account created successfully!")
    user.show_details()

def login():
    account_number = input("Enter your account number: ")
    return users.get(account_number)

def main_menu(user):
    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. Show Account Details")
        print("5. Logout")
        choice = input("Enter your choice: ")

        if choice == '1':
            amount = float(input("Enter amount to deposit: "))
            transactions.deposit(user, amount)
        elif choice == '2':
            amount = float(input("Enter amount to withdraw: "))
            transactions.withdraw(user, amount)
        elif choice == '3':
            receiver_account_number = input("Enter receiver's account number: ")
            receiver = users.get(receiver_account_number)
            if receiver:
                amount = float(input("Enter amount to transfer: "))
                transactions.transfer(user, receiver, amount)
            else:
                print("Receiver account not found.")
        elif choice == '4':
            user.show_details()
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    while True:
        print("\nWelcome to the Banking App!")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            create_account()
        elif choice == '2':
            user = login()
            if user:
                print(f"Welcome, {user.name}!")
                main_menu(user)
            else:
                print("Invalid account number.")
        elif choice == '3':
            data_manager.save_data(users)
            break
        else:
            print("Invalid choice.")