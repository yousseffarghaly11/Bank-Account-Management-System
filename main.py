from bank import Bank
from exceptions import BankError, InvalidAmountError, InsufficientFundsError

# 1. Create the bank
bank = Bank("Misr Bank")

# 2. Add customers
ahmed = bank.add_customer("Ahmed", "29901011234567")
mona = bank.add_customer("Mona", "30005051234567")
print("Customers:", ahmed, "|", mona)
print("-" * 50)###########################################################################

# 3. Open accounts (Savings for Ahmed with 1000, Current for Mona with 500)
savings_acc = bank.open_account(ahmed, "savings", 1000)
current_acc = bank.open_account(mona, "current", 500)
print(savings_acc)
print(current_acc)
print("-" * 50)###########################################################################

# 4. Test deposit, withdrawal, and monthly interest
savings_acc.deposit(500)       # Balance becomes 1500
savings_acc.withdraw(200)      # Balance becomes 1300
savings_acc.add_interest()     # Add monthly interest to savings account
print("After deposit, withdrawal, and interest:", savings_acc)
print("-" * 50)###########################################################################

# 5. Test overdraft in CurrentAccount
# Mona has 500 balance + 1000 overdraft limit (1500 total available)
current_acc.withdraw(800)      # Succeeds, balance becomes -300
print("Current account after overdraft:", current_acc)
print("-" * 50)###########################################################################

# 6. Test transfer between two accounts
bank.transfer(savings_acc.number, current_acc.number, 600)
print("After transfer:")
print(savings_acc)
print(current_acc)
print("-" * 50)###########################################################################

# 7. Test custom exceptions handling
try:
    savings_acc.deposit(-100)  # Error: negative deposit amount
except InvalidAmountError as e:
    print("Deposit error:", e)

try:
    savings_acc.withdraw(99999)  # Error: insufficient funds
except InsufficientFundsError as e:
    print("Withdrawal error:", e)

try:
    bank.transfer(savings_acc.number, 9999, 100)  # Error: account not found
except BankError as e:
    print("Transfer error:", e)

print("-" * 50)###########################################################################

# 8. Print transaction history for each account
print(f"Transaction history for {savings_acc.owner.name}:")
for tx in savings_acc.history:
    print(" ", tx)

print(f"\nTransaction history for {current_acc.owner.name}:")
for tx in current_acc.history:
    print(" ", tx)