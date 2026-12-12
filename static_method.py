# Static Method

class BankAccount:
    MIN_BALANCE = 100 # CAPITALIZE CONSTANT IN CLASS
    
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            print(f"{self.owner}'s prev balance : ${self.balance}")
            self.balance += amount
            print(f"{self.owner}'s new balance : ${self.balance}")
        else: print("Deposit amount must be positive.") 
        
    @staticmethod # same rule for all, also reinforces ENCAPSULATION 
    def is_valid_interest_rate(rate):
        return 0 <= rate <= 5 # True/False
    
account = BankAccount("Alice", 500)
account.deposit(10)

print(BankAccount.is_valid_interest_rate(3)) # we have to call on the whole class
print(BankAccount.is_valid_interest_rate(0))
print(BankAccount.is_valid_interest_rate(10))

# ideal for classes personal domain but not needed for any specific instance