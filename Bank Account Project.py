#Bank Account Project

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner= owner
        self.balance= balance
    
    def deposit(self, amount):
        self.balance += amount #keep adding up to the existing balance
        print(f"Deposited {amount}, New Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("insufficient Funds")
        else:
            self.balance -=amount #keep deducting to the existing balance
            print(f"withdrew {amount}, New Balance: {self.balance}")

    def check_balance(self):
        print(f"Account balance for {self.owner} is {self.balance}")


account1 = BankAccount("Tobi", 20000) #create an account with a deposit
account2 = BankAccount("Nifemi", 10000)

#account1 wants to withdraw
account1.withdraw(5000)
account1.deposit(30000)
# account2.check_balance()