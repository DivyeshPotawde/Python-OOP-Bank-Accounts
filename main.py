# Custom Exceptions

class InvalidWithdrawalError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


class MinimumBalanceError(Exception):
    pass


class OverdraftLimitError(Exception):
    pass


class Account:                          #parent class
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    
    
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidWithdrawalError(
                "Withdrawal amount must be positive"
            )

        if amount > self.balance:
            raise InsufficientFundsError(
                "Insufficient balance!"
            )

        self.balance -= amount
        print(f"Remaining balance: ₹{self.balance}")


class Savings(Account):
    def __init__(self, name, balance, minimum_balance=500):
        super().__init__(name, balance)
        self.minimum_balance = minimum_balance

        
    
    def withdraw(self, amount):
         if amount <= 0:
             raise InvalidWithdrawalError(
            "Withdrawal amount must be positive"
            )

         if amount > self.balance:
             raise InsufficientFundsError(
            "Insufficient balance!"
         )

         if self.balance - amount < self.minimum_balance:
            raise MinimumBalanceError(
            "Minimum balance of ₹500 must be maintained"
         )

         self.balance -= amount
         print(f"Savings balance remaining: ₹{self.balance}")



class Current(Account):
    def __init__(self, name, balance, overdraft_limit=2000):
        super().__init__(name, balance)
        self.overdraft_limit = overdraft_limit

    
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidWithdrawalError(
                "Withdrawal amount must be positive"
            )

        if self.balance - amount < -self.overdraft_limit:
            raise OverdraftLimitError(
                "Overdraft limit exceeded!"
            )

        self.balance -= amount
        print(f"Current balance remaining: ₹{self.balance}")


# Savings Account Testing

savings1 = Savings("Amit", 5000)

# Test 1: Successful withdrawal
print("\n--- Test 1: Successful Withdrawal ---")
try:
    savings1.withdraw(1000)
except (InvalidWithdrawalError, InsufficientFundsError, MinimumBalanceError) as error:
    print("Transaction failed:", error)

# Test 2: Insufficient balance
print("\n--- Test 2: Insufficient Balance ---")
try:
    savings1.withdraw(6000)
except (InvalidWithdrawalError, InsufficientFundsError, MinimumBalanceError) as error:
    print("Transaction failed:", error)

# Test 3: Minimum balance violation
print("\n--- Test 3: Minimum Balance Violation ---")
try:
    savings1.withdraw(3700)
except (InvalidWithdrawalError, InsufficientFundsError, MinimumBalanceError) as error:
    print("Transaction failed:", error)

# # Test 4: Invalid withdrawal amount
# print("\n--- Test 4: Invalid Amount ---")
# try:
#     savings1.withdraw(-500)
# except (InvalidWithdrawalError, InsufficientFundsError, MinimumBalanceError) as error:
#     print("Transaction failed:", error)


# Current Account Testing

current_test = Current("Raj", 3000, overdraft_limit=2000)

# Test 1: Successful withdrawal with overdraft
print("\n--- Test 1: Valid Withdrawal ---")
try:
    current_test.withdraw(4000)
except (InvalidWithdrawalError, OverdraftLimitError) as error:
    print("Transaction failed:", error)

# Test 2: Overdraft limit exceeded
print("\n--- Test 2: Overdraft Limit ---")
try:
    current_test.withdraw(1500)
except (InvalidWithdrawalError, OverdraftLimitError) as error:
    print("Transaction failed:", error)

# Test 3: Invalid withdrawal amount
print("\n--- Test 3: Invalid Amount ---")
try:
    current_test.withdraw(-500)
except (InvalidWithdrawalError, OverdraftLimitError) as error:
    print("Transaction failed:", error)
