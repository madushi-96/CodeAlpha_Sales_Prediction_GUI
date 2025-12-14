import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# Load dataset
df = pd.read_csv("data/advertising.csv")

# Remove unnecessary column if present
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# Features (inputs) and target (output)
X = df[["TV", "Radio", "Newspaper"]]
y = df["Sales"]

# Create and train the model
model = LinearRegression()
model.fit(X, y)

# Create model directory if it does not exist
os.makedirs("model", exist_ok=True)

# Save trained model
joblib.dump(model, "model/sales_model.pkl")

print("Model trained and saved successfully as model/sales_model.pkl")
