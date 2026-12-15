
import csv
import numpy as np


class CSVLoader:

    def __init__(self, filename):
        self.filename = filename

    def load_transactions(self):

        records = []

        try:

            with open(self.filename, "r", newline="") as file:

                reader = csv.DictReader(file)

                required = {
                    "transaction_id",
                    "account_id",
                    "customer_name",
                    "amount",
                    "type",
                    "date",
                    "location",
                    "status"
                }

                if not reader.fieldnames or not required.issubset(reader.fieldnames):
                    raise ValueError("CSV columns are missing!")

                for row in reader:

                    amount = float(row["amount"])

                    if amount < 0:
                        raise ValueError("Negative transaction amount!")

                    if row["type"] not in ["Deposit", "Withdrawal"]:
                        raise ValueError("Invalid transaction type!")

                    records.append(row)

        except FileNotFoundError:
            print("CSV file not found!")
            return None

        except (ValueError, OSError, csv.Error) as error:
            print("CSV loading error:", error)
            return None

        if not records:
            print("CSV file contains no transactions!")
            return None

        amounts = np.array(
            [float(r["amount"]) for r in records],
            dtype=float
        )

        account_ids = np.array(
            [int(r["account_id"]) for r in records],
            dtype=int
        )

        print("CSV loaded successfully!")
        print("Total records:", len(records))

        return records, amounts, account_ids
