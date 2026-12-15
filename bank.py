
from customer import Customer
from transactions import Transaction


class Bank:

    def __init__(self):
        self.accounts = {}
        self.transaction = Transaction()
        self.next_id = 1001

    def create_account(self, name, balance):

        if not name.strip():
            print("Name cannot be empty!")
            return

        if balance < 0:
            print("Initial balance cannot be negative!")
            return

        account = Customer(self.next_id, name, balance)

        self.accounts[self.next_id] = account

        print("Account created!")
        print("Account ID:", self.next_id)

        self.next_id += 1

    def deposit(self, account_id, amount):

        if account_id not in self.accounts:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        self.accounts[account_id].balance += amount

        self.transaction.add_transaction(
            account_id, amount, "Deposit"
        )

        print("Deposit successful!")

    def withdraw(self, account_id, amount):

        if account_id not in self.accounts:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        account = self.accounts[account_id]

        if amount > account.balance:
            print("Insufficient balance!")
            return

        account.balance -= amount

        self.transaction.add_transaction(
            account_id, amount, "Withdrawal"
        )

        print("Withdrawal successful!")

    def check_balance(self, account_id):

        if account_id in self.accounts:
            print("Current Balance:",
                  self.accounts[account_id].balance)
        else:
            print("Account not found!")

    def show_transactions(self, account_id):

        self.transaction.show_history(account_id)
