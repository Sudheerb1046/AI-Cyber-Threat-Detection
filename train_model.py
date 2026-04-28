import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("dataset.csv")

X = data[["duration", "protocol_type", "src_bytes", "dst_bytes", "count"]]
y = data["label"]

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained successfully")
print("model.pkl created")