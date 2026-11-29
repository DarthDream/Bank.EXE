class Payment:
    def __init__(self, account):
        self.account = account

    def makePayment(self, amount):
        if not self.account.validateAmount(amount):
            print("Invalid amount!")
            return

        if amount > self.account.balance:
            print("Insufficient balance!")
            return

        self.account.withdraw(amount)
        print("Payment successful!")

    def showPaymentInfo(self):
        print(f"Owner: {self.account.owner}")
        print(f"Account Number: {self.account.accountNumber}")
        print(f"Balance: {self.account.balance}")
