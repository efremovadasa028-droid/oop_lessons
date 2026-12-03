from account import BankAccount
from exceptions import *

class CreditAccount(BankAccount):

    def __init__(self, number, owner, balance, credit_limit = 50_000.0):
        super().__init__(number, owner, balance)
        self._sredit_limit = credit_limit

    @property
    def credit_limit(self):
        return self._credit_limit

    def withdraw(self, amount):
        if amount < 0:
            raise InvalidAmountError(amount)
        
        available = self.balance + self.credit_limit
        if available < amount:
            raise TooBigAmountError(available, amount)
        self.balance -= amount