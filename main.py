import os
from bank import Bank
from storage import save_bank, load_bank
from menu import run

PATH = "bank.json"

bank = load_bank(PATH) if os.path.exists(PATH) else Bank("Nile Bank")
run(bank)
save_bank(bank, PATH)
print("Saved.")