from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Transaction:
    kind: str
    amount: float
    balance_after: float
    time: datetime = field(default_factory=datetime.now)

    def __str__(self):
        return f"[{self.time:%Y-%m-%d %H:%M}] {self.kind:<10} {self.amount:>10.2f} | Balance: {self.balance_after:.2f}"