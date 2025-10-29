from user import User
import transactions
import data_manager
import biller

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
        print("4. Pay Bills")
        print("5. Mobile Payment")
        print("6. Show Account Details")
        print("7. Logout")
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
            biller.display_billers()
            biller_id = input("Enter the ID of the biller you want to pay: ")
            selected_biller = biller.get_biller(biller_id)
            if selected_biller:
                amount = float(input(f"Enter amount to pay to {selected_biller['name']}: "))
                transactions.pay_bill(user, selected_biller, amount)
            else:
                print("Biller not found.")
        elif choice == '5':
            merchant_name = input("Enter the merchant's name: ")
            amount = float(input(f"Enter amount to pay to {merchant_name}: "))
            transactions.mobile_payment(user, merchant_name, amount)
        elif choice == '6':
            user.show_details()
        elif choice == '7':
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