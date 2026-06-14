import sqlite3

conn = sqlite3.connect("bank.db")

cursor = conn.cursor()

customer_id = int(input("Enter Customer ID: "))
amount = float(input("Enter Transaction Amount: "))
location = input("Enter Location: ")
device = input("Enter Device: ")
transaction_time = input("Enter Transaction Time (0-23): ")
fraud = int(input("Fraud? (0 = No, 1 = Yes): "))

cursor.execute("""
INSERT INTO transactions
(customer_id, amount, location, device, transaction_time, fraud)
VALUES (?, ?, ?, ?, ?, ?)
""",
(customer_id, amount, location, device, transaction_time, fraud)
)

conn.commit()

print("Transaction Added Successfully")

conn.close()