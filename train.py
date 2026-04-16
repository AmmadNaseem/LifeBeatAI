import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# Load data
data = pd.read_csv('data/heart.csv')

print('First 5 rows of the dataset:')
print(data.head())

print('\nDataset summary:')
print(data.info())

# Drop unnecessary columns
data = data.drop(["id", "bp_category", "bp_category_encoded"], axis=1)

print('\nDataset after dropping unnecessary columns:')
print(data.head())

# Define features and target
X = data.drop('cardio', axis=1)
y = data['cardio']

# STEP 1: Split data FIRST
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# STEP 2: Scale AFTER split
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# STEP 3: Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# STEP 4: Accuracy
accuracy = model.score(X_test, y_test)
print("\nModel Accuracy:", accuracy)

# STEP 5: Test prediction
sample = X_test[0].reshape(1, -1)
prediction = model.predict(sample)

print("Prediction:", prediction)
print("Actual:", y_test.iloc[0])

# Save model
joblib.dump(model, "model/heart_model.pkl")

# Save scaler
joblib.dump(scaler, "model/scaler.pkl")

# Save feature names
joblib.dump(X.columns.tolist(), "model/features.pkl")