import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("processed/s3_features.csv")

features = df[["bucket_age_days", "is_public","encrypted","logging_enabled", "risk_score"]]

model = IsolationForest(contamination=0.2, random_state=42)
df["anomaly"] = model.fit_predict(features)

df["anomaly_label"] = df["anomaly"].apply(
    lambda x: "ANOMALY" if x == -1 else "NORMAL"
)

df.to_csv("alerts/s3_ml_alerts.csv", index=False)

print("S3 ML anomaly detection completed.")
