import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("dataset.csv")

# Remove unwanted columns
df = df.drop(["Student_ID", "Name"], axis=1)

# Create encoders
encoders = {}

categorical_columns = [
    "Department",
    "Gender",
    "Internet_Access",
    "Family_Support",
    "Final_Grade"
]

for column in categorical_columns:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    encoders[column] = le

# Features and Target
X = df.drop("Final_Grade", axis=1)
y = df["Final_Grade"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Create models folder
os.makedirs("models", exist_ok=True)

# Save Model
with open("models/student_model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save Encoders
with open("models/encoder.pkl", "wb") as f:
    pickle.dump(encoders, f)

print("Model trained successfully!")
print("Files saved in models folder.")