from customer import Customer
from account import SavingsAccount, CurrentAccount
from loan import Loan
from exceptions import BankError


class Bank:
    def __init__(self, name: str):
        self.name = name
        self.customers = {}
        self.accounts = {}
        self.loans = []

    def add_customer(self, name: str, national_id: str) -> Customer:
        customer = Customer(name, national_id)
        self.customers[national_id] = customer
        return customer

    def open_account(self, customer: Customer, kind: str = "savings", balance: float = 0.0):
        if kind == "savings":
            account = SavingsAccount(customer, balance)
        else:
            account = CurrentAccount(customer, balance)
        self.accounts[account.number] = account
        return account

    def find_account(self, number: int):
        account = self.accounts.get(number)
        if account is None:
            raise BankError(f"Account #{number} not found")
        return account

    def transfer(self, from_number: int, to_number: int, amount: float):
        src = self.find_account(from_number)
        dst = self.find_account(to_number)
        src.withdraw(amount)
        dst.deposit(amount)

    def find_customer(self, national_id: str) -> Customer:
        customer = self.customers.get(national_id)
        if customer is None:
            raise BankError(f"Customer {national_id} not found")
        return customer

    def give_loan(self, customer: Customer, amount: float, annual_rate: float, months: int) -> Loan:
        loan = Loan(amount, annual_rate, months)
        self.loans.append(loan)
        if customer.accounts:
            customer.accounts[0].deposit(amount)
        return loan