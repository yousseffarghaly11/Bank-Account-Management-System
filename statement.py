import csv

def export_statement(account, filepath: str):
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "Kind", "Amount", "Balance After"])
        for tx in account.history:
            writer.writerow([
                f"{tx.time:%Y-%m-%d %H:%M}",
                tx.kind,
                f"{tx.amount:.2f}",
                f"{tx.balance_after:.2f}",
            ])