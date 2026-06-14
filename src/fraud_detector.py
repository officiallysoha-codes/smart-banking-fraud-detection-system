import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

print("=== Fraud Detection System ===")
print("\nHow do you want to search?")

print("1. Customer ID")
print("2. Account Number")
print("3. Mobile Number")
print("4. Government Identifier")
print("5. Customer Name")

choice = input("\nEnter Choice: ")

if choice == "1":

    customer_id = input("Enter Customer ID: ")

    cursor.execute(
        "SELECT * FROM customers WHERE customer_id = ?",
        (customer_id,)
    )

    customer = cursor.fetchone()

    if customer is None:
        print("\nCustomer Not Found!")

    else:
        print("\nCustomer Details:")
        print(customer)

        cursor.execute(
            "SELECT * FROM transactions WHERE customer_id = ?",
            (customer_id,)
        )

        transactions = cursor.fetchall()

        print("\nTransaction History:")

        if len(transactions) == 0:
            print("No transactions found.")

        else:

            locations = []
            devices = []
            amounts = []

            for transaction in transactions:
                locations.append(transaction[3].lower())
                devices.append(transaction[4].lower())
                amounts.append(transaction[2])

            usual_location = max(set(locations), key=locations.count)
            usual_device = max(set(devices), key=devices.count)

            average_amount = sum(amounts) / len(amounts)

            print("\nCustomer Behaviour Profile")
            print("Usual Location:", usual_location)
            print("Usual Device:", usual_device)
            print("Average Amount:", round(average_amount, 2))

            print("\nTransaction Analysis")

            for transaction in transactions:

                print(transaction)

                amount = transaction[2]
                location = transaction[3]
                device = transaction[4]
                time = int(transaction[5])

                risk_score = 0

                if amount > average_amount * 2:
                    risk_score += 1

                if location.lower() != usual_location:
                    risk_score += 1

                if device.lower() != usual_device:
                    risk_score += 1

                if 1 <= time <= 5:
                    risk_score += 1

                print("\nFraud Analysis:")

                if risk_score >= 3:
                    print("HIGH FRAUD RISK")

                elif risk_score == 2:
                    print("MEDIUM FRAUD RISK")

                else:
                    print("LOW FRAUD RISK")
                print("-" * 40)

elif choice == "2":

    account_number = input("Enter Account Number: ")

    cursor.execute(
        "SELECT * FROM customers WHERE account_number = ?",
        (account_number,)
    )

    customer = cursor.fetchone()

    if customer:
        print("\nCustomer Details:")
        print(customer)
    else:
        print("Customer Not Found!")

elif choice == "3":

    mobile_number = input("Enter Mobile Number: ")
    print("Mobile Number Search Not Implemented Yet")

elif choice == "4":

    identifier_type = input(
        "Enter Identifier Type (PAN/Aadhaar/VoterID/DrivingLicense): "
    )

    identifier_value = input(
        f"Enter {identifier_type} Number: "
    )

    print(
        f"Searching using {identifier_type}: {identifier_value}"
    )

    print("Identifier Search Not Implemented Yet")

elif choice == "5":

    customer_name = input("Enter Customer Name: ")

    cursor.execute(
        "SELECT * FROM customers WHERE name = ?",
        (customer_name,)
    )

    customer = cursor.fetchone()

    if customer:
        print("\nCustomer Details:")
        print(customer)
    else:
        print("Customer Not Found!")

else:
    print("Invalid Choice")

conn.close()