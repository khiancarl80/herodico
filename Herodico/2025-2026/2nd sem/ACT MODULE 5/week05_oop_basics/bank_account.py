class BankAccount_khb:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.balance = balance
    
    def deposit_khb(self, amount):
        self.balance += amount
        print("Deposit successful")
    
    def withdraw_khb(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_khb(self):
        print("Balance:", self.balance)

account_khb = BankAccount_khb("Juan", 5000)
account_khb.deposit_khb(1000)
account_khb.withdraw_khb(2000)
account_khb.display_balance_khb()
