class BankAccount:
    def __init__(self):
        self.balance = 0 

    def withdraw(self, amount):
        self.balance -= amount
        return self.balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

BA_Kim = BankAccount()
BA_Kim.deposit(100)
BA_Kim.deposit(100)
BA_Kim.withdraw(50)
print(BA_Kim.balance)

BA_Tim = BankAccount()
BA_Tim.deposit(50)
BA_Tim.withdraw(50)
BA_Tim.deposit(20)
print(BA_Tim.balance)
