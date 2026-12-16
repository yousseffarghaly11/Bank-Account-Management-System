from dataclasses import dataclass


@dataclass
class Installment:
    number: int
    payment: float
    interest: float
    principal: float
    remaining: float


class Loan:
    def __init__(self, amount: float, annual_rate: float, months: int):
        self.amount = amount
        self.annual_rate = annual_rate
        self.months = months

    def monthly_payment(self) -> float:
        r = self.annual_rate / 12
        if r == 0:
            return self.amount / self.months
        return self.amount * r / (1 - (1 + r) ** (-self.months))

    def schedule(self) -> list[Installment]:
        r = self.annual_rate / 12
        payment = self.monthly_payment()
        remaining = self.amount
        rows = []
        for n in range(1, self.months + 1):
            interest = remaining * r
            principal = payment - interest
            remaining = max(0.0, remaining - principal)
            rows.append(Installment(n, payment, interest, principal, remaining))
        return rows