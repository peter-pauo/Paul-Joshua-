import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from user import User

class TestUser(unittest.TestCase):

    def test_user_creation(self):
        user = User("Jules")
        self.assertEqual(user.name, "Jules")
        self.assertEqual(user.balance, 100000.0)
        self.assertEqual(len(user.account_number), 10)

if __name__ == '__main__':
    unittest.main()