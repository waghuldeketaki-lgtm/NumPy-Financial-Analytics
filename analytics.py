
import numpy as np


class FinancialAnalytics:

    def __init__(self, transactions):
        self.transactions = transactions

    def get_data(self):

        if not self.transactions:
            print("No transaction data available!")
            return None, None, None

        amounts = np.array(
            [t["amount"] for t in self.transactions],
            dtype=float
        )

        account_ids = np.array(
            [t["account_id"] for t in self.transactions]
        )

        types = np.array(
            [t["type"] for t in self.transactions]
        )

        return amounts, account_ids, types

    def financial_summary(self):

        amounts, account_ids, types = self.get_data()

        if amounts is None:
            return

        deposits = amounts[types == "Deposit"]
        withdrawals = amounts[types == "Withdrawal"]

        print("\n===== FINANCIAL SUMMARY =====")

        print("Total Deposits:", np.sum(deposits))
        print("Total Withdrawals:", np.sum(withdrawals))
        print("Total Transaction Value:", np.sum(amounts))
        print("Average Transaction:", np.mean(amounts))
        print("Maximum Transaction:", np.max(amounts))
        print("Minimum Transaction:", np.min(amounts))
        print("Standard Deviation:", np.std(amounts))

        print("Number of Transactions:", len(amounts))

    def customer_ranking(self):

        amounts, account_ids, types = self.get_data()

        if amounts is None:
            return

        unique_ids = np.unique(account_ids)

        totals = np.array([
            np.sum(amounts[account_ids == account_id])
            for account_id in unique_ids
        ])

        order = np.argsort(totals)[::-1]

        print("\n===== CUSTOMER TRANSACTION RANKING =====")

        for rank, index in enumerate(order, start=1):

            print(
                rank,
                "Account:", unique_ids[index],
                "Transaction Volume:", totals[index]
            )

    def fraud_detection(self, threshold=10000):

        amounts, account_ids, types = self.get_data()

        if amounts is None:
            return

        suspicious = amounts >= threshold

        print("\n===== SUSPICIOUS TRANSACTIONS =====")

        if np.any(suspicious):

            for i in np.where(suspicious)[0]:

                print(
                    "Account:", account_ids[i],
                    "Amount:", amounts[i],
                    "Type:", types[i]
                )

        else:
            print("No suspicious transactions detected.")
