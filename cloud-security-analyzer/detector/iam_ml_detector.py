import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("processed/iam_features.csv")

features = df[[
    "user_age_days",
    "num_policies",
    "inactive",
    "over_privileged",
    "max_access_key_age",
    "risk_score"
]]

model = IsolationForest(contamination=0.2, random_state=42)
df["anomaly"] = model.fit_predict(features)

df["anomaly_label"] = df["anomaly"].apply(
    lambda x: "ANOMALY" if x == -1 else "NORMAL"
)

df.to_csv("alerts/iam_ml_alerts.csv", index=False)

print("IAM ML anomaly detection completed.")
