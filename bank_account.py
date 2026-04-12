class Account :
    def __init__(self , account_number:str , account_holder:str , account_balance : float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_balance = float(account_balance)

    def deposit(self , amount:float) :
        if amount <= 0 :
            print('Deposit amount should be positive.')
        else :
            self.account_balance += amount
        
    def withdraw(self , amount:float):
        if amount <= self.account_balance and amount > 0 :
            self.account_balance -= amount
        else:
            print("insuffisant amount")
        
    def check_balance(self):
        return self.account_balance
    


my_account = Account("123456", "abdou", 500.0)

my_account.deposit(200.0)
my_account.withdraw(150.0)

print(f"Balance: ${my_account.check_balance():.2f}")

