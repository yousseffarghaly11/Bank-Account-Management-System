import json
from datetime import datetime
from bank import Bank
from account import Account
from transaction import Transaction


def save_bank(bank, path):
    data = {
        "name": bank.name,
        "customers": [],
        "accounts": [],
    }
    for c in bank.customers.values():
        data["customers"].append({
            "name": c.name,
            "national_id": c.national_id,
        })
    for acc in bank.accounts.values():
        history = []
        for t in acc.history:
            history.append({
                "kind": t.kind,
                "amount": t.amount,
                "balance_after": t.balance_after,
                "timestamp": t.timestamp.isoformat(),
            })
        data["accounts"].append({
            "number": acc.number,
            "kind": type(acc).__name__,
            "owner_id": acc.owner.national_id,
            "balance": acc.balance,
            "history": history,
        })
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def load_bank(path):
    with open(path, "r") as f:
        data = json.load(f)
    bank = Bank(data["name"])
    for c in data["customers"]:
        bank.add_customer(c["name"], c["national_id"])
    for a in data["accounts"]:
        owner = bank.find_customer(a["owner_id"])
        kind = "savings" if a["kind"] == "SavingsAccount" else "current"
        acc = bank.open_account(owner, kind, a["balance"])
        del bank.accounts[acc.number]
        acc.number = a["number"]
        bank.accounts[acc.number] = acc
        acc.history = [
            Transaction(
                t["kind"],
                t["amount"],
                t["balance_after"],
                datetime.fromisoformat(t["timestamp"]),
            )
            for t in a["history"]
        ]
    if bank.accounts:
        Account._next_number = max(bank.accounts.keys()) + 1
    return bank