import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Load dataset
df = pd.read_csv("attendance.csv")

# Input features
X = df[['days_taken', 'balance_remaining']]

# Target column
y = df['risk']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = DecisionTreeClassifier()

model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

# Sample prediction
prediction = model.predict(pd.DataFrame([[10, 2]],
                 columns=['days_taken', 'balance_remaining']))

print("Prediction for (10 leave days, balance 2):", prediction[0])