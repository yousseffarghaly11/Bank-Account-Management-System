from exceptions import BankError

class WrongPinError(BankError):
    pass

class CardLockedError(BankError):
    pass

class Card:
    MAX_TRIES = 3

    def __init__(self, account, pin: str):
        self.account = account
        self.__pin = pin
        self.failed = 0
        self.locked = False

    def check_pin(self, pin: str):
        if self.locked:
            raise CardLockedError("Card is locked")
        if pin != self.__pin:
            self.failed += 1
            if self.failed >= self.MAX_TRIES:
                self.locked = True
            raise WrongPinError(f"Wrong PIN ({self.failed}/{self.MAX_TRIES})")
        self.failed = 0

    def withdraw(self, pin: str, amount: float):
        self.check_pin(pin)
        self.account.withdraw(amount)