from Service.bankService import BankService


def menu():
    print("""
    ========= BANK SYSTEM =========
        1. Create Account
        2. Search Account
        3. Show All Accounts
        4. Delete Account
        5. Deposit
        6. Withdraw
        7. Show Balance
        8. Show Transactions
        9. Make Payment
             0. Exit
    """)


def getAmount(message):
    try:
        amount = float(input(message))
        return amount
    except ValueError:
        print("Please enter a valid number!")
        return None


def app():
    bank = BankService()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            owner = input("Enter owner name: ")
            accountNumber = input("Enter account number: ")
            bank.createAccount(owner, accountNumber)

        elif choice == "2":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                print(f"Owner: {account.owner}")
                print(f"Account Number: {account.accountNumber}")
                print(f"Balance: {account.balance}")

        elif choice == "3":
            bank.showAllAccounts()

        elif choice == "4":
            accountNumber = input("Enter account number: ")
            bank.deleteAccount(accountNumber)

        elif choice == "5":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                amount = getAmount("Enter amount: ")

                if amount is not None:
                    account.deposit(amount)

        elif choice == "6":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                amount = getAmount("Enter amount: ")

                if amount is not None:
                    account.withdraw(amount)

        elif choice == "7":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                account.showBalance()

        elif choice == "8":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                account.showTransactions()

        elif choice == "9":
            accountNumber = input("Enter account number: ")
            amount = getAmount("Enter payment amount: ")

            if amount is not None:
                bank.makePayment(accountNumber, amount)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")