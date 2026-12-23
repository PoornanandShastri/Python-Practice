# Requirements
# Create a class called BankAccount.
# Attribute / Method	Requirement
# account_holder	Public attribute
# __balance	Private attribute
# __init__()	Initialize account holder and balance
# deposit(amount)	Add money to balance
# withdraw(amount)	Deduct money from balance
# get_balance()	Return current balance
# 2. Business rules
# 1. Initial balance cannot be negative.
# 2. Deposit amount must be greater than zero.
# 3. Withdrawal amount must be greater than zero.
# 4. Withdrawal cannot exceed the available balance.
# 5. Balance should not be directly accessible through the normal public 
#  attribute interface.
class BankAccount:
    def __init__(self,account_holder,balance):
        if balance < 0:
             raise ValueError("Initial balance cannot be negative")
        self.account_holder=account_holder
        self.__balance=balance


    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
                    raise ValueError("Withdral must be positive")
        elif  amount > self.__balance:
            raise ValueError("Low balance")
        self.__balance -= amount

    def get_balance(self):
        return f"Balacse of {self.account_holder} is: {int(self.__balance)}"

account = BankAccount(101,1000)
account.deposit(10000)
print(account.get_balance())
account.withdraw(1000)
print(account.get_balance())