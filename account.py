from exceptions import InvalidAmountError, InsufficientFundsError
from transaction import Transaction


class Account:
    _next_number = 1001

    def __init__(self, owner, balance: float = 0.0):
        self.number = Account._next_number
        Account._next_number += 1
        self.owner = owner
        self._balance = balance
        self.history = []
        owner.accounts.append(self)

    @property
    def balance(self):
        return self._balance

    def _record(self, kind: str, amount: float):
        tx = Transaction(kind, amount, self._balance)
        self.history.append(tx)

    def deposit(self, amount: float):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive")
        self._balance += amount
        self._record("DEPOSIT", amount)

    def can_withdraw(self, amount: float) -> bool:
        return amount <= self._balance

    def withdraw(self, amount: float):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive")
        if not self.can_withdraw(amount):
            raise InsufficientFundsError("Not enough balance")
        self._balance -= amount
        self._record("WITHDRAW", amount)

    def __str__(self):
        return f"{type(self).__name__} #{self.number} ({self.owner.name}) - Balance: {self._balance:.2f}"


class SavingsAccount(Account):
    def __init__(self, owner, balance: float = 0.0, rate: float = 0.05):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        interest = self._balance * (self.rate / 12)
        self.deposit(interest)


class CurrentAccount(Account):
    def __init__(self, owner, balance: float = 0.0, overdraft: float = 1000.0):
        super().__init__(owner, balance)
        self.overdraft = overdraft

    def can_withdraw(self, amount: float) -> bool:
        return amount <= self._balance + self.overdraft