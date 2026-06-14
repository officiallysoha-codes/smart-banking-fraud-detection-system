import sqlite3

# Connect to database
conn = sqlite3.connect("bank.db")

# Create cursor
cursor = conn.cursor()

# Create Customer Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    account_number TEXT UNIQUE
)
""")

# Create Transactions Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    amount REAL,
    location TEXT,
    device TEXT,
    transaction_time TEXT,
    fraud INTEGER,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)
""")
customer_id = int(input("Enter Customer ID: "))
name = input("Enter Customer Name: ")
age = int(input("Enter Customer Age: "))
account_number = input("Enter Account Number: ")

cursor.execute("""
INSERT INTO customers
(customer_id, name, age, account_number)
VALUES (?, ?, ?, ?)
""", (customer_id, name, age, account_number))
# Save changes
conn.commit()

print("Database and Tables Created Successfully")

# Close connection
conn.close()