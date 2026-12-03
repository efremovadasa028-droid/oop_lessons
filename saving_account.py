from account import BankAccount

class SavingAccount(BankAccount):
    interest_rate = 7.0

    def __init__(self, number, owner, balance):
        super().__init__(number, owner, balance)

    def set_rate(self, rate):
        self.interest_rate = rate

    def add_interest(self, rate):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest