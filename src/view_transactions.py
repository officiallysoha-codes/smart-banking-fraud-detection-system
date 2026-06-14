import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM transactions")

transactions = cursor.fetchall()

print("Transactions:")
for transaction in transactions:
    print(transaction)

conn.close()