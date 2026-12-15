
import csv
import numpy as np

amounts = []
account_ids = []
names = []
types = []
statuses = []

with open("data/transactions.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        amounts.append(float(row["amount"]))
        account_ids.append(int(row["account_id"]))
        names.append(row["customer_name"])
        types.append(row["type"])
        statuses.append(row["status"])

amounts = np.array(amounts)
account_ids = np.array(account_ids)
types = np.array(types)
statuses = np.array(statuses)

print("Total Transactions:", len(amounts))
print("Total Transaction Value:", np.sum(amounts))
print("Average Transaction:", np.mean(amounts))
print("Maximum Transaction:", np.max(amounts))
print("Minimum Transaction:", np.min(amounts))

print("\nTotal Deposits:",
      np.sum(amounts[types == "Deposit"]))

print("Total Withdrawals:",
      np.sum(amounts[types == "Withdrawal"]))

print("\nFlagged Transactions:",
      np.sum(statuses == "Flagged"))
