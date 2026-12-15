
import csv
import numpy as np


class CSVLoader:

    def __init__(self, filename):
        self.filename = filename

    def load_transactions(self):

        records = []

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

        try:
            with open(
                self.filename,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                if not reader.fieldnames or not required.issubset(reader.fieldnames):
                    raise ValueError("CSV columns are missing!")

                for line_number, row in enumerate(reader, start=2):

                    amount = float(row["amount"])
                    account_id = int(row["account_id"])

                    if not np.isfinite(amount) or amount <= 0:
                        raise ValueError(
                            f"Invalid amount at line {line_number}"
                        )

                    if account_id <= 0:
                        raise ValueError(
                            f"Invalid account ID at line {line_number}"
                        )

                    if row["type"] not in ["Deposit", "Withdrawal"]:
                        raise ValueError(
                            f"Invalid transaction type at line {line_number}"
                        )

                    if not row["transaction_id"].strip():
                        raise ValueError(
                            f"Missing transaction ID at line {line_number}"
                        )

                    records.append(row)

        except (FileNotFoundError, ValueError, OSError, csv.Error) as error:
            print("CSV loading error:", error)
            return None

        if not records:
            print("CSV file contains no transactions!")
            return None

        try:
            amounts = np.array(
                [float(row["amount"]) for row in records],
                dtype=float
            )

            account_ids = np.array(
                [int(row["account_id"]) for row in records],
                dtype=int
            )

        except (ValueError, TypeError) as error:
            print("Invalid CSV data:", error)
            return None

        return records, amounts, account_ids
