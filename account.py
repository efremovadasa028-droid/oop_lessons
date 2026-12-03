from exceptions import InvalidAmountError, TooBigAmountError, BankError

class BankAccount:

    def __init__(self, number, owner, balance = 0.0):
        self.__number = number
        self._balance = balance
        self.owner = owner

    @property
    def number(self):
        return self.__number

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, new_balance):
        if new_balance < 0:
            raise InvalidAmountError(new_balance)
        else:
            self._balance = new_balance

    def deposit(self, amount):
        if amount < 0:
            raise InvalidAmountError(amount)
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount < 0:
            raise InvalidAmountError(amount)
        if self.balance < amount:
            raise TooBigAmountError(self.balance, amount)
        self.balance -= amount

    def __str__(self):
        return f"Счет {self.__number} ({self.owner}:{self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.__number == other.__number and self.balance == other.balance and self.owner == other.owner
       