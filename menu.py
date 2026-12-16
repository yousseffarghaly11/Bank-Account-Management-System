from exceptions import BankError

def ask_amount(prompt):
    return float(input(prompt))

def ask_account(bank, prompt):
    num = int(input(prompt))
    return bank.find_account(num)

def handle(bank, choice):
    if choice == "1":
        name = input("Name: ")
        nid = input("National ID: ")
        bank.add_customer(name, nid)
        print("Customer added.")
    elif choice == "2":
        nid = input("National ID: ")
        owner = bank.find_customer(nid)
        kind = input("Type (savings/current): ")
        opening = ask_amount("Opening deposit: ")
        acc = bank.open_account(owner, kind, opening)
        print("Opened:", acc)
    elif choice == "3":
        acc = ask_account(bank, "Account #: ")
        acc.deposit(ask_amount("Amount: "))
        print("New balance:", acc)
    elif choice == "4":
        acc = ask_account(bank, "Account #: ")
        acc.withdraw(ask_amount("Amount: "))
        print("New balance:", acc)
    elif choice == "5":
        src = int(input("From #: "))
        dst = int(input("To #: "))
        bank.transfer(src, dst, ask_amount("Amount: "))
        print("Transfer done.")
    elif choice == "6":
        for acc in bank.accounts.values():
            print(acc)
    else:
        print("Unknown choice.")

def run(bank):
    while True:
        print("\n1) New customer  2) Open account  3) Deposit")
        print("4) Withdraw      5) Transfer      6) Accounts  0) Exit")
        choice = input("Choose: ")
        if choice == "0":
            break
        try:
            handle(bank, choice)
        except (BankError, ValueError) as e:
            print("Error:", e)