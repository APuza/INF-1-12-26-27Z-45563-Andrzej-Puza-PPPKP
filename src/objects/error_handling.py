class InvalidAmountError(ValueError):
    # No extra code is needed here.
    pass


class InsufficientFundsError(ValueError):
    # No extra code is needed here.
    pass


class BankAccount:
    def __init__(self, balance=0):
        # Save the balance in the account.
        self.balance = balance

    def get_balance(self):
        # Return the current balance.
        return self.balance

    def deposit(self, amount):
        # Raise InvalidAmountError if amount is not positive.

        # Add amount to the balance.
        if amount <= 0:
            raise InvalidAmountError 
        else:
            self.balance += amount

    def withdraw(self, amount):
        # Raise InvalidAmountError if amount is not positive.

        # Raise InsufficientFundsError if amount is greater than the balance.

        # Subtract amount from the balance.
        if amount <= 0:
            raise InvalidAmountError
        elif amount > self.balance:
            raise InsufficientFundsError
        else:
            self.balance -= amount
