import sqlite3
from sklearn.ensemble import RandomForestClassifier

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM transactions")
transactions = cursor.fetchall()

X = []
y = []

for transaction in transactions:

    amount = transaction[2]

    location = transaction[3].lower()
    if location == "kolkata":
        location = 0
    else:
        location = 1

    device = transaction[4].lower()
    if device == "samsung":
        device = 0
    else:
        device = 1

    time = int(transaction[5])

    fraud = transaction[6]

    X.append([amount, location, device, time])
    y.append(fraud)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

print("Model Trained Successfully!")

test_transaction = [[60000, 1, 1, 2]]

prediction = model.predict(test_transaction)

probability = model.predict_proba(test_transaction)

print("\nPrediction:", prediction[0])

print(
    "Fraud Probability:",
    round(probability[0][1] * 100, 2),
    "%"
)
risk = probability[0][1] * 100

if risk >= 80:
    print("Risk Level: HIGH")

elif risk >= 50:
    print("Risk Level: MEDIUM")

else:
    print("Risk Level: LOW")

if prediction[0] == 1:
    print("🚨 Fraud Detected")
else:
    print("✅ Not Fraud")

conn.close()