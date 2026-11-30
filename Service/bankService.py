from Models.bankAccount import BankAccount
from Payment.payment import Payment


class BankService:
    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):
        if balance < 0:
            print("Invalid balance!")
            return

        if self.searchAccount(accountNumber, False):
            print("Account already exists!")
            return

        account = BankAccount(owner, accountNumber, balance)
        self.accounts.append(account)
        print("Account created successfully!")

    def searchAccount(self, accountNumber, showMessage=True):
        for account in self.accounts:
            if account.accountNumber == accountNumber:
                return account

        if showMessage:
            print("Account not found!")

        return None

    def showAllAccounts(self):
        if not self.accounts:
            print("No accounts found!")
            return

        for account in self.accounts:
            print(f"Owner: {account.owner}")
            print(f"Account Number: {account.accountNumber}")
            print(f"Balance: {account.balance}")
            print("--------------------")

    def deleteAccount(self, accountNumber):
        account = self.searchAccount(accountNumber)

        if account:
            self.accounts.remove(account)
            BankAccount.countOfUsers -= 1
            print("Account deleted successfully!")

    def makePayment(self, accountNumber, amount):
        account = self.searchAccount(accountNumber)

        if account:
            payment = Payment(account)
            payment.makePayment(amount)