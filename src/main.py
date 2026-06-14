while True:

    print("\n===== BANK FRAUD DETECTION SYSTEM =====")

    print("1. Add Customer")
    print("2. Add Transaction")
    print("3. View Customers")
    print("4. View Transactions")
    print("5. Fraud Detection")
    print("6. Train Model")
    print("7. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        exec(open("create_database.py").read())

    elif choice == "2":
        exec(open("add_transaction.py").read())

    elif choice == "3":
        exec(open("view_customers.py").read())

    elif choice == "4":
        exec(open("view_transactions.py").read())

    elif choice == "5":
        exec(open("fraud_detector.py", encoding="utf-8").read())

    elif choice == "6":
        exec(open("train.py").read())

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")