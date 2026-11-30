class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):
        if balance < 0:
            print("Invalid balance!")
            return

        self.owner = owner
        self.accountNumber = accountNumber
        self.balance = balance

        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        return amount > 0

    def deposit(self, amount):
        if BankAccount.validateAmount(amount):
            self.balance += amount
            self.transactions.append(f"Deposit: +{amount}")
            print("Money deposited successfully!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if not BankAccount.validateAmount(amount):
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdraw: -{amount}")
            print("Money withdrawn successfully!")

    def showBalance(self):
        print(f"Balance: {self.balance}")

    def showTransactions(self):
        if not self.transactions:
            print("No transactions found!")
        else:
            for transaction in self.transactions:
                print(transaction)

    @classmethod
    def showAllAccountCount(cls):
        print(f"Total accounts: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls, name):
        if name:
            cls.bankName = name
        else:
            print("Invalid bank name!")