
from bank import Bank

bank = Bank()

while True:

    print("\n===== SMART BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter choice: ")

    try:

        if choice == "1":

            name = input("Enter customer name: ")
            balance = float(input("Enter initial balance: "))

            bank.create_account(name, balance)

        elif choice == "2":

            account_id = int(input("Enter account ID: "))
            amount = float(input("Enter amount: "))

            bank.deposit(account_id, amount)

        elif choice == "3":

            account_id = int(input("Enter account ID: "))
            amount = float(input("Enter amount: "))

            bank.withdraw(account_id, amount)

        elif choice == "4":

            account_id = int(input("Enter account ID: "))
            bank.check_balance(account_id)

        elif choice == "5":

            account_id = int(input("Enter account ID: "))
            bank.show_transactions(account_id)

        elif choice == "6":

            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numeric input!")
