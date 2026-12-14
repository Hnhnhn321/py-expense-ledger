"""JSON-backed personal expense ledger."""

import json
from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path


@dataclass
class Expense:
    amount: float
    category: str
    description: str
    spent_on: str


class ExpenseLedger:
    """Manage expense entries and category summaries."""

    def __init__(self, storage_path: Path | None = None) -> None:
        self.storage_path = storage_path
        self.entries: list[Expense] = []
        if storage_path and storage_path.exists():
            raw = json.loads(storage_path.read_text(encoding="utf-8"))
            self.entries = [Expense(**item) for item in raw]

    def add(self, amount: float, category: str, description: str, spent_on: str | None = None) -> Expense:
        if amount <= 0:
            raise ValueError("Expense amount must be positive.")
        if not category.strip():
            raise ValueError("Category cannot be empty.")
        entry = Expense(
            amount=round(amount, 2),
            category=category.strip().lower(),
            description=description.strip(),
            spent_on=spent_on or date.today().isoformat(),
        )
        self.entries.append(entry)
        self.save()
        return entry

    def total_by_category(self, month_prefix: str | None = None) -> dict[str, float]:
        totals: dict[str, float] = defaultdict(float)
        for item in self.entries:
            if month_prefix and not item.spent_on.startswith(month_prefix):
                continue
            totals[item.category] = round(totals[item.category] + item.amount, 2)
        return dict(sorted(totals.items()))

    def grand_total(self, month_prefix: str | None = None) -> float:
        return round(sum(self.total_by_category(month_prefix).values()), 2)

    def save(self) -> None:
        if self.storage_path is not None:
            payload = [asdict(e) for e in self.entries]
            self.storage_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
