
print("Welcome to the Bank Account Management System")

class exception(Exception):
    pass 

class bankaccount:
    def __init__(self, acc_no,balance,min_bal):
        self.acc_no = acc_no
        self.balance = balance
        self.min_bal = min_bal

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposit successful. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance and self.balance - amount < self.min_bal:
            raise exception("Insufficient funds cant withdraw")
        self.balance -= amount
        print(f"Withdrawal successful. New balance: {self.balance}")

    def get_balance(self):
        print(" ur current balance is: ", self.balance)
        return self.balance
    

try:
    acc1 = bankaccount("12345", 1000, 500)
    acc1.deposit(500)
    acc1.withdraw(200)
    print("Current balance:", acc1.get_balance())

    n = int(input("Enter amount to withdraw: "))
    acc1.withdraw(n)
except exception as e:
    print(e)
