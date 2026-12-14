import tempfile
import unittest
from pathlib import Path
from src.ledger import ExpenseLedger


class TestExpenseLedger(unittest.TestCase):
    def test_add_and_summarize_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "ledger.json"
            ledger = ExpenseLedger(db)
            ledger.add(12.50, "Food", "Lunch", "2026-12-01")
            ledger.add(7.50, "food", "Coffee", "2026-12-02")
            ledger.add(45.00, "Travel", "Train", "2026-11-15")

            reloaded = ExpenseLedger(db)
            self.assertEqual(reloaded.total_by_category("2026-12"), {"food": 20.0})
            self.assertEqual(reloaded.grand_total(), 65.0)

    def test_rejects_non_positive_amount(self):
        ledger = ExpenseLedger()
        with self.assertRaises(ValueError):
            ledger.add(0, "food", "Invalid")


if __name__ == "__main__":
    unittest.main()
