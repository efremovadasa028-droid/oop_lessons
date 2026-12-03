from account import BankAccount
from credit_account import CreditAccount
from saving_account import SavingAccount

class Client:

    def __init__(self, name):
        self.name = name
        self._accounts = []

    def add_account(self, account):
        self._accounts.append(account)

    @property
    def accounts(self):
        return self._accounts