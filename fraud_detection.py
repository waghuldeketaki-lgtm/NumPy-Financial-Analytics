
import numpy as np


class FraudDetection:

    def __init__(self, transactions):
        self.transactions = transactions

    def analyze_transactions(self):

        if not self.transactions:
            print("No transaction data available!")
            return

        amounts = np.array([
            float(t["amount"]) for t in self.transactions
        ])

        account_ids = np.array([
            int(t["account_id"]) for t in self.transactions
        ])

        transaction_types = np.array([
            t["type"] for t in self.transactions
        ])

        # Calculate statistical values

        average = np.mean(amounts)
        std_deviation = np.std(amounts)

        print("\n===== FRAUD DETECTION REPORT =====")

        print("Average Transaction:", average)
        print("Standard Deviation:", std_deviation)

        # Identify unusually large transactions

        threshold = average + (2 * std_deviation)

        unusual = amounts > threshold

        print("\nUnusual Transactions:")

        if np.any(unusual):

            for i in np.where(unusual)[0]:

                print(
                    "Account:", account_ids[i],
                    "Amount:", amounts[i],
                    "Type:", transaction_types[i]
                )

        else:
            print("No unusual transactions found.")

    def customer_risk_score(self):

        if not self.transactions:
            print("No transaction data available!")
            return

        account_ids = np.array([
            int(t["account_id"]) for t in self.transactions
        ])

        amounts = np.array([
            float(t["amount"]) for t in self.transactions
        ])

        unique_accounts = np.unique(account_ids)

        print("\n===== CUSTOMER RISK SCORES =====")

        for account in unique_accounts:

            customer_amounts = amounts[
                account_ids == account
            ]

            # Risk indicators

            large_transactions = np.sum(
                customer_amounts >= 10000
            )

            frequent_transactions = len(customer_amounts)

            high_amounts = np.sum(
                customer_amounts >= 20000
            )

            # Risk score

            score = (
                large_transactions * 15 +
                frequent_transactions * 2 +
                high_amounts * 20
            )

            score = min(score, 100)

            if score >= 60:
                risk = "HIGH"

            elif score >= 30:
                risk = "MEDIUM"

            else:
                risk = "LOW"

            print(
                "Account:", account,
                "| Score:", score,
                "| Risk:", risk
            )
