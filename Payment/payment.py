class Payment:
    def __init__(self, account):
        self.account = account

    def makePayment(self, amount):
        if self.account.balance >= amount:
            self.account.withdraw(amount)
            print("Payment successful!")
        else:
            print("Insufficient balance!")

    def showPaymentInfo(self):
        print(f"Owner: {self.account.owner}")
        print(f"Account Number: {self.account.accountNumber}")
        print(f"Balance: {self.account.balance}")
