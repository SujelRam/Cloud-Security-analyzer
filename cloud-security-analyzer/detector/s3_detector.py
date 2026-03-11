import csv

alerts = []

with open("processed/s3_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:

        if int(row["is_public"]) == 1:
            alerts.append([
                row["bucket_name"],
                "HIGH",
                "Public S3 bucket detected"
            ])

        if int(row["encrypted"]) == 0:
            alerts.append([
                row["bucket_name"],
                "MEDIUM",
                "S3 bucket encryption disabled"
            ])

        if int(row["logging_enabled"]) == 0:
            alerts.append([
                row["bucket_name"],
                "LOW",
                "S3 access logging disabled"
            ])

        if int(row["bucket_age_days"]) > 180:
            alerts.append([
                row["bucket_name"],
                "LOW",
                "Old S3 bucket (>180 days)"
            ])

with open("alerts/s3_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["resource", "severity", "issue"])
    writer.writerows(alerts)

print("Enhanced S3 rule-based alerts generated.")
