# Protected and Private Method 

class BankAccount:
    MIN_BALANCE = 100 # CAPITALIZE CONSTANT IN CLASS
    
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self._balance = balance
        
    def deposit(self, amount):
        if self._is_valid_amount(amount):
            print(f"{self.owner}'s prev balance : ${self._balance}")
            self._balance += amount
            self.__log_transaction("deposit", amount)
        else: print("Deposit amount must be positive.") 
        
    def _is_valid_amount(self, amount):
        return amount > 0  
    
    def __log_transaction(self, transaction_type, amount):
        print(f"Logging {transaction_type} of ${amount}. New balance = ${self._balance}")
        
    @staticmethod # same rule for all, also reinforces ENCAPSULATION 
    def is_valid_interest_rate(rate):
        return 0 <= rate <= 5 # True/False
    
account = BankAccount("Alice", 500)
account.deposit(10)

# account._is_valid_amount(200) # can be accessed but we should not do it...

account.__log_transaction("withdral", 300) # can't be accessed