import json
import csv
from datetime import datetime, timezone

with open("data/s3_data.json", "r") as f:
    s3_data = json.load(f)

rows = []

for bucket in s3_data:
    created = datetime.fromisoformat(bucket["created_on"])
    age_days = (datetime.now(timezone.utc) - created).days

    is_public = 1 if bucket["public_access"] else 0
    encrypted = 1 if bucket["encrypted"] else 0
    logging_enabled = 1 if bucket["logging_enabled"] else 0

    # Risk score logic
    risk_score = 10
    if is_public:
        risk_score += 40
    if not encrypted:
        risk_score += 20
    if not logging_enabled:
        risk_score += 10
    if age_days > 180:
        risk_score += 10

    risk_score = min(risk_score, 100)

    rows.append([
        bucket["bucket_name"],
        age_days,
        is_public,
        encrypted,
        logging_enabled,
        risk_score
    ])

with open("processed/s3_features.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "bucket_name",
        "bucket_age_days",
        "is_public",
        "encrypted",
        "logging_enabled",
        "risk_score"
    ])
    writer.writerows(rows)

print("Enhanced S3 features processed successfully.")
