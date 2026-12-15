pip install numpy

import numpy as np
from datetime import datetime


class BankSystem:

    def __init__(self):
        self.accounts = {}
        self.transactions = []

    def create_account(self, name, balance):

        account_id = len(self.accounts) + 1001

        self.accounts[account_id] = {
            "name": name,
            "balance": balance
        }

        print("Account created successfully!")
        print("Account ID:", account_id)

    def deposit(self, account_id, amount):

        if account_id not in self.accounts:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        self.accounts[account_id]["balance"] += amount

        self.transactions.append(
            [account_id, amount, "Deposit"]
        )

        print("Deposit successful!")

    def withdraw(self, account_id, amount):

        if account_id not in self.accounts:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        balance = self.accounts[account_id]["balance"]

        if amount > balance:
            print("Insufficient balance!")
            return

        self.accounts[account_id]["balance"] -= amount

        self.transactions.append(
            [account_id, amount, "Withdrawal"]
        )

        print("Withdrawal successful!")

    def show_balance(self, account_id):

        if account_id in self.accounts:
            print("Balance:",
                  self.accounts[account_id]["balance"])
        else:
            print("Account not found!")


bank = BankSystem()

while True:

    print("\n===== SMART BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter customer name: ")
        balance = float(input("Enter initial balance: "))

        bank.create_account(name, balance)

    elif choice == "2":

        account_id = int(input("Enter account ID: "))
        amount = float(input("Enter deposit amount: "))

        bank.deposit(account_id, amount)

    elif choice == "3":

        account_id = int(input("Enter account ID: "))
        amount = float(input("Enter withdrawal amount: "))

        bank.withdraw(account_id, amount)

    elif choice == "4":

        account_id = int(input("Enter account ID: "))
        bank.show_balance(account_id)

    elif choice == "5":
        print("Thank you for using Smart Banking!")
        break

    else:
        print("Invalid choice!")
import numpy as np

transactions = np.array([
    500, 1000, 250, 5000,
    700, 12000, 300, 900
])

print("Total:", np.sum(transactions))
print("Average:", np.mean(transactions))
print("Maximum:", np.max(transactions))
print("Minimum:", np.min(transactions))
print("Standard Deviation:", np.std(transactions))

suspicious = transactions[transactions > 5000]

print("Suspicious Transactions:", suspicious)
