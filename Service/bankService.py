from Models.bankAccount import BankAccount

class BankService:
    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):
        account = BankAccount(owner, accountNumber, balance)
        self.accounts.append(account)
        print("Account created successfully!")

    def searchAccount(self, accountNumber):
        for account in self.accounts:
            if account.accountNumber == accountNumber:
                return account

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
