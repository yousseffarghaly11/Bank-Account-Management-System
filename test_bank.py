import os
import tempfile
import unittest
from bank import Bank
from card import Card
from loan import Loan
from storage import save_bank, load_bank
from exceptions import (
    InsufficientFundsError,
    NegativeAmountError,
    CardLockedError,
)

class TestBank(unittest.TestCase):
    def setUp(self):
        self.bank = Bank("Test Bank")
        self.sara = self.bank.add_customer("Sara", "101")
        self.acc = self.bank.open_account(self.sara, "savings", 100)

    def test_deposit(self):
        self.acc.deposit(50)
        self.assertEqual(self.acc.balance, 150)

    def test_negative_deposit_fails(self):
        with self.assertRaises(NegativeAmountError):
            self.acc.deposit(-10)

    def test_overdraft_blocked_on_savings(self):
        with self.assertRaises(InsufficientFundsError):
            self.acc.withdraw(200)

    def test_current_allows_overdraft(self):
        cur = self.bank.open_account(self.sara, "current", 100)
        cur.withdraw(300)
        self.assertEqual(cur.balance, -200)

    def test_failed_transfer_leaves_balances_intact(self):
        ali = self.bank.add_customer("Ali", "102")
        dst = self.bank.open_account(ali, "savings", 50)
        with self.assertRaises(InsufficientFundsError):
            self.bank.transfer(self.acc.number, dst.number, 500)
        self.assertEqual(self.acc.balance, 100)
        self.assertEqual(dst.balance, 50)

    def test_card_locks_after_three_wrong_pins(self):
        card = Card(self.acc, "1234", limit=500)
        for _ in range(3):
            card.pay(10, "0000")
        with self.assertRaises(CardLockedError):
            card.pay(10, "1234")

    def test_loan_schedule_ends_at_zero(self):
        loan = Loan(self.acc, 1200, annual_rate=0.12, months=12)
        rows = loan.schedule()
        self.assertEqual(len(rows), 12)
        self.assertAlmostEqual(rows[-1]["remaining"], 0.0, places=2)

    def test_save_and_load_roundtrip(self):
        self.acc.deposit(25)
        fd, path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        try:
            save_bank(self.bank, path)
            loaded = load_bank(path)
            restored = loaded.find_account(self.acc.number)
            self.assertEqual(restored.balance, 125)
            self.assertEqual(len(restored.history), 2)
        finally:
            os.remove(path)

if __name__ == "__main__":
    unittest.main()