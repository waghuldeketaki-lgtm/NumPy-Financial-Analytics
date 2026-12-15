
import json
import os


class Storage:

    def __init__(self):

        self.data_folder = "data"

        os.makedirs(self.data_folder, exist_ok=True)

        self.customer_file = os.path.join(
            self.data_folder, "customers.json"
        )

        self.transaction_file = os.path.join(
            self.data_folder, "transactions.json"
        )

    def save_data(self, accounts, transactions):

        customers = []

        for account_id, account in accounts.items():

            customers.append({
                "account_id": account.customer_id,
                "name": account.name,
                "balance": account.balance
            })

        try:

            with open(self.customer_file, "w") as file:
                json.dump(customers, file, indent=4)

            with open(self.transaction_file, "w") as file:
                json.dump(transactions, file, indent=4)

            print("Banking data saved successfully!")

        except OSError as error:
            print("Storage error:", error)

    def load_data(self):

        try:

            with open(self.customer_file, "r") as file:
                customers = json.load(file)

        except FileNotFoundError:
            customers = []

        except (json.JSONDecodeError, OSError) as error:
            print("Customer data error:", error)
            customers = []

        try:

            with open(self.transaction_file, "r") as file:
                transactions = json.load(file)

        except FileNotFoundError:
            transactions = []

        except (json.JSONDecodeError, OSError) as error:
            print("Transaction data error:", error)
            transactions = []

        return customers, transactions
