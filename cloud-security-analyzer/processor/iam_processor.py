import json
import csv
from datetime import datetime, timezone

with open("data/iam_data.json", "r") as f:
    iam_data = json.load(f)

rows = []

for user in iam_data:
    created = datetime.fromisoformat(user["created_on"])
    user_age_days = (datetime.now(timezone.utc) - created).days

    num_policies = user["num_policies"]
    inactive = 1 if user["inactive"] else 0
    max_key_age = max(user["access_key_ages"], default=0)

    # Over-privileged check
    admin_policy = any("Admin" in p for p in user["policies"])
    over_privileged = 1 if admin_policy else 0

    # Risk score logic
    risk_score = 10
    if inactive:
        risk_score += 20
    if num_policies >= 3:
        risk_score += 30
    if over_privileged:
        risk_score += 30
    if max_key_age > 90:
        risk_score += 20

    risk_score = min(risk_score, 100)

    rows.append([
        user["username"],
        user_age_days,
        num_policies,
        inactive,
        over_privileged,
        max_key_age,
        risk_score
    ])

with open("processed/iam_features.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "username",
        "user_age_days",
        "num_policies",
        "inactive",
        "over_privileged",
        "max_access_key_age",
        "risk_score"
    ])
    writer.writerows(rows)

print("Enhanced IAM features processed successfully.")
