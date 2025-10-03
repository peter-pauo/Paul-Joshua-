import json
from user import User

def save_data(users, filename="data.json"):
    data = {account_number: user.__dict__ for account_number, user in users.items()}
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def load_data(filename="data.json"):
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            users = {}
            for account_number, user_data in data.items():
                user = User(user_data['name'])
                user.account_number = user_data['account_number']
                user.balance = user_data['balance']
                users[account_number] = user
            return users
    except (FileNotFoundError, json.JSONDecodeError):
        return {}