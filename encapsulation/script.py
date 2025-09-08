# Encapsulation

class BadBankAccount:
    def __init__(self, initial_balance):
        self.balance = initial_balance  # Public attribute

account = BadBankAccount(100)
account.balance = -1
# print(account.balance)  # Output: -1 (Invalid state)

# class GoodBankAccount:
class BankAccount:
    def __init__(self):
        self._balance = 0.0
    
    #Create a getter for balance
    @property
    def balance(self):
        return self._balance
    
    ## Don't create a setter for balance to prevent direct : Encapsulation  
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

account = BankAccount()
print(account.balance)  # Output: 0.0

account.deposit(100.99)
print(account.balance)  # Output: 100.99
account.withdraw(50)
print(account.balance)  # Output: 50.
account.withdraw(100)  # Raises ValueError: Insufficient funds