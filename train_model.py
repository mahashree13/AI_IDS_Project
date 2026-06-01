import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

data = {
    "duration":[2,5,1,10,8,15,3,7],
    "protocol":["tcp","udp","tcp","udp","tcp","udp","tcp","udp"],
    "src_bytes":[100,5000,150,7000,120,8000,130,6500],
    "failed_login":[0,1,0,1,0,1,0,1],
    "label":["normal","attack","normal","attack","normal","attack","normal","attack"]
}

df = pd.DataFrame(data)

encoder = LabelEncoder()
df["protocol"] = encoder.fit_transform(df["protocol"])
df["label"] = encoder.fit_transform(df["label"])

X = df.drop("label", axis=1)
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

joblib.dump(model, "models/ids_model.pkl")

print("Model saved")