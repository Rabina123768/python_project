class AppError(Exception):
    pass

class InsufficientBalanceException(AppError):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(
            f"Insufficient Balance.\n"
            f"Cannot withdraw amount: {amount:.2f}\n"
        )

class MaxDepositException(AppError):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(
            "You cannot deposit amout more than 1,00,000.00\n"
            f"Your amount is {amount: .2f}\n "
        )
class MinDepositException(AppError):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(
            "You cannot deposit amout less than 500\n"
            f"Your amount is {amount: .2f}\n "
        )

class MaxWithdrawException(AppError):
    def __init__(self):
        super().__init__(
            "You cannot withdraw amout more than 1,00,000.00\n"
        )

class MinWithdrawException(AppError):
    def __init__(self):
        super().__init__(
            "You cannot withdraw amount less than 500.00\n"
        )
class MaxTransferException(AppError):
    def __init__(self):
        super().__init__(
            "You cannot transfer amout more than 1,00,000.00"
        )

class MinTransferException(AppError):
    def __init__(self):
        super().__init__(
            "You cannot transfer amount less than 500.00"
        )


class WrongChoiceException(AppError):
    def __init__(self, choice):
        self.choice = choice
        super().__init__(f"'{choice}' is not a valid menu option.")


class InvalidAccountNumberException(AppError):
    def __init__(self):
        super().__init__(
            "Invalid Account number"
        )