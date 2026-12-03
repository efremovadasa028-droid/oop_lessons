from bank import Bank
from exceptions import ThisAccountTypeNotExistsError, ClientNotFoundError

class ATM:

    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts

    def find_account_by_type(self, client_name, account_type):
        for client in self._clients.values():
            if client.name == client_name:
                for account in client._accounts:
                    if account.type == account_type:
                        return account
                    
                raise ThisAccountTypeNotExistsError(client_name)

        raise ClientNotFoundError(client_name)

    def withdraw(self, client_name, account_type, amount):
        account = self.find_account_by_type(client_name, account_type)    
        account.withdraw(amount)

    def deposit(self, client_name, account_type, amount):
        account = self.find_account_by_type(client_name, account_type)
        account.deposit(amount)