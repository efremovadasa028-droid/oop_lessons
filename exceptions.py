class BankError(Exception):
    pass

class InvalidAmountError(BankError):

    def __init__(self, amount):
        self.amount = amount
        super().__init__(f"Некорректная сумма {amount}, сумма должна быть положительной")

class TooBigAmountError(BankError):

    def __init__(self, amount, balance):
        self.amount = amount
        self.balance = balance
        super().__init__(f"Недостаточно средств. Баланс: {balance}, запрошенная сумма: {amount}")

class ThisAccountTypeAlreadyExistsError(BankError):

    def __init__(self, account_type):
        self.account_type = account_type
        super().__init__(f"Тип аккаунта {account_type} уже существует у клиента")

class ThisAccountTypeNotExistsError(BankError):

    def __init__(self, account_type):
        self.account.type = account_type
        super().__init__(f"Тип аккаунта {account_type} не сущетсвует у клиента")

class ClientNotFoundError(BankError):

    def __init__(self, client_name):
        self.client_name = client_name
        super().__init__(f"Аккаунт клиерта {client_name} не найден")