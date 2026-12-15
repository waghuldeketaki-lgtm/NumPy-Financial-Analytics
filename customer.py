
class Customer:

    def __init__(self, customer_id, name, balance):
        self.customer_id = customer_id
        self.name = name
        self.balance = balance

    def display_customer(self):
        print("\n--- CUSTOMER DETAILS ---")
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Balance:", self.balance)
