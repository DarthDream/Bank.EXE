
from Service.bankService import BankService


def menu():
    print("""
    ===== BANK SYSTEM =====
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
            bank.searchAccount(accountNumber)

        elif choice == "3":
            bank.showAllAccounts()

        elif choice == "4":
            accountNumber = input("Enter account number: ")
            bank.deleteAccount(accountNumber)

        elif choice == "5":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                amount = float(input("Enter amount: "))
                account.deposit(amount)

        elif choice == "6":
            accountNumber = input("Enter account number: ")
            account = bank.searchAccount(accountNumber)

            if account:
                amount = float(input("Enter amount: "))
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
            amount = float(input("Enter payment amount: "))
            bank.makePayment(accountNumber, amount)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")