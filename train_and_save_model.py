import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import joblib

# Sample data
data = {
    "Age": [25, 40, 35, 28],
    "Income": [30000, 15000, 40000, 25000],
    "Loan_Amount": [5000, 10000, 7000, 4000],
    "Default": [0, 1, 0, 0],
    "Credit_Score": [2, 0, 2, 1]  # 2 = Good, 1 = Average, 0 = Poor
}

df = pd.DataFrame(data)

X = df[['Age', 'Income', 'Loan_Amount', 'Default']]
y = df['Credit_Score']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("✅ Model saved successfully as model.pkl")
