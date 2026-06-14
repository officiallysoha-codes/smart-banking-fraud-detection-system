import sqlite3

conn = sqlite3.connect("bank.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM customers")

customers = cursor.fetchall()

print("Customers:")

for customer in customers:
    print(customer)

conn.close()