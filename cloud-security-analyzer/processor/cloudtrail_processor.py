import json
import csv

with open("data/cloudtrail_data.json", "r") as f:
    trails = json.load(f)

rows = []

for trail in trails:
    risk = 10
    if not trail["logging_enabled"]:
        risk += 40
    if not trail["multi_region"]:
        risk += 20

    risk = min(risk, 100)

    rows.append([
        trail["trail_name"],
        int(trail["logging_enabled"]),
        int(trail["multi_region"]),
        risk
    ])

with open("processed/cloudtrail_features.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "trail_name",
        "logging_enabled",
        "multi_region",
        "risk_score"
    ])
    writer.writerows(rows)

print("CloudTrail features processed successfully.")
