import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

# Generate synthetic dataset
np.random.seed(42)
n_samples = 200
data = {
    "area": np.random.randint(500, 4000, n_samples),
    "bedrooms": np.random.randint(1, 5, n_samples),
    "bathrooms": np.random.randint(1, 4, n_samples),
    "location_type": np.random.choice(["urban", "suburban", "rural"], n_samples)
}

df = pd.DataFrame(data)

# Encode location_type
df["location_encoded"] = df["location_type"].map({"urban": 3, "suburban": 2, "rural": 1})

# Target: price (based on area, rooms, etc.)
df["price"] = (
    df["area"] * 300
    + df["bedrooms"] * 10000
    + df["bathrooms"] * 7000
    + df["location_encoded"] * 15000
    + np.random.randint(20000, 80000, n_samples)
)

# Split data
X = df[["area", "bedrooms", "bathrooms", "location_encoded"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "house_model.pkl")
print("✅ Model saved as house_model.pkl")