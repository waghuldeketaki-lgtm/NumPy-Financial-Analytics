
class Transaction:

    def __init__(self):
        self.history = []

    def add_transaction(self, account_id, amount, transaction_type):

        record = {
            "account_id": account_id,
            "amount": amount,
            "type": transaction_type
        }

        self.history.append(record)

    def show_history(self, account_id):

        print("\n--- TRANSACTION HISTORY ---")

        found = False

        for transaction in self.history:

            if transaction["account_id"] == account_id:
                print(transaction)
                found = True

        if not found:
            print("No transactions found!")
