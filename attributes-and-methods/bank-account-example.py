# Static vs. Instance Method Example

class BankAccount:
    MIN_BALANCE = 100

    def __init__(self, owner, balance = 0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if self.is_valid_ammount(amount):
            self._balance += amount
            self.__log_transaction("deposit", amount)
        else:
            print("Deposit amount must be positive.")
    
    def _is_valid_ammount(self, amount):
        return amount > 0
    
    def __log_transaction(self, transaction_type, amount):
        print(f"Logging {transaction_type} of {amount}$ for {self.owner}. New balance: {self._balance}$")

    @staticmethod
    def is_valid_interest_rate(rate):
        return 0 <= rate <= 0.05
    
if __name__ == "__main__":
    account = BankAccount("Alice", 500)
    account.deposit(150)
    
    print(BankAccount.is_valid_interest_rate(0.03))  # True
    print(BankAccount.is_valid_interest_rate(0.1))   # False