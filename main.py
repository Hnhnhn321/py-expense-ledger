"""CLI for tracking personal expenses."""

import argparse
from pathlib import Path
from src.ledger import ExpenseLedger


def main() -> None:
    parser = argparse.ArgumentParser(description="Expense ledger CLI")
    parser.add_argument("--db", type=Path, default=Path("expenses.json"))
    sub = parser.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add")
    add_p.add_argument("amount", type=float)
    add_p.add_argument("category")
    add_p.add_argument("description")
    add_p.add_argument("--date", default=None)

    sum_p = sub.add_parser("summary")
    sum_p.add_argument("--month", default=None, help="YYYY-MM prefix")

    args = parser.parse_args()
    ledger = ExpenseLedger(args.db)
    if args.cmd == "add":
        entry = ledger.add(args.amount, args.category, args.description, args.date)
        print("Recorded:", entry)
    else:
        for cat, amt in ledger.total_by_category(args.month).items():
            print(f"{cat}: {amt:.2f}")
        print(f"Total: {ledger.grand_total(args.month):.2f}")


if __name__ == "__main__":
    main()
