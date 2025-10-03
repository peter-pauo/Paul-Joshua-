import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from user import User
from transactions import deposit, withdraw, transfer

class TestTransactions(unittest.TestCase):

    def setUp(self):
        self.user1 = User("Alice")
        self.user1.balance = 100000.0
        self.user2 = User("Bob")
        self.user2.balance = 100000.0

    def test_deposit(self):
        deposit(self.user1, 5000)
        self.assertEqual(self.user1.balance, 105000.0)
        deposit(self.user1, -10)
        self.assertEqual(self.user1.balance, 105000.0)

    def test_withdraw(self):
        withdraw(self.user1, 30000)
        self.assertEqual(self.user1.balance, 70000.0)
        withdraw(self.user1, 80000)
        self.assertEqual(self.user1.balance, 70000.0)
        withdraw(self.user1, -10)
        self.assertEqual(self.user1.balance, 70000.0)

    def test_transfer(self):
        transfer(self.user1, self.user2, 50000)
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)
        transfer(self.user1, self.user2, 60000)
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)
        transfer(self.user1, self.user2, -10)
        self.assertEqual(self.user1.balance, 50000.0)
        self.assertEqual(self.user2.balance, 150000.0)

if __name__ == '__main__':
    unittest.main()