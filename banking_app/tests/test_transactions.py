import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from user import User
from transactions import deposit, withdraw, transfer, pay_bill, mobile_payment
from biller import get_biller

class TestTransactions(unittest.TestCase):

    def setUp(self):
        self.user1 = User("Alice")
        self.user1.balance = 100000.0
        self.user2 = User("Bob")
        self.user2.balance = 100000.0

    def test_deposit(self):
        # Reset balance for consistent testing
        self.user1.balance = 100000.0
        deposit(self.user1, 5000)
        self.assertEqual(self.user1.balance, 105000.0)
        deposit(self.user1, -10)
        self.assertEqual(self.user1.balance, 105000.0)

    def test_withdraw(self):
        # Reset balance for consistent testing
        self.user1.balance = 100000.0
        withdraw(self.user1, 30000)
        self.assertEqual(self.user1.balance, 70000.0)
        withdraw(self.user1, 80000)
        self.assertEqual(self.user1.balance, 70000.0) # Insufficient funds
        withdraw(self.user1, -10)
        self.assertEqual(self.user1.balance, 70000.0)

    def test_transfer(self):
        # Reset balance for consistent testing
        self.user1.balance = 100000.0
        self.user2.balance = 100000.0
        transfer(self.user1, self.user2, 50000)
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)
        transfer(self.user1, self.user2, 60000) # Insufficient funds
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)
        transfer(self.user1, self.user2, -10)
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)

    def test_pay_bill(self):
        # Reset balance for consistent testing
        self.user1.balance = 100000.0
        biller = get_biller("1000000001")
        pay_bill(self.user1, biller, 15000)
        self.assertEqual(self.user1.balance, 85000.0)
        pay_bill(self.user1, biller, 90000) # Insufficient funds
        self.assertEqual(self.user1.balance, 85000.0)
        pay_bill(self.user1, biller, -10)
        self.assertEqual(self.user1.balance, 85000.0)

    def test_mobile_payment(self):
        # Reset balance for consistent testing
        self.user1.balance = 100000.0
        mobile_payment(self.user1, "Shoprite", 5000)
        self.assertEqual(self.user1.balance, 95000.0)
        mobile_payment(self.user1, "Game", 100000) # Insufficient funds
        self.assertEqual(self.user1.balance, 95000.0)
        mobile_payment(self.user1, "Bokky", -20)
        self.assertEqual(self.user1.balance, 95000.0)

if __name__ == '__main__':
    unittest.main()