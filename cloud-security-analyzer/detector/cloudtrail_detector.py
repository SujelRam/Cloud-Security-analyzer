import csv

alerts = []

with open("processed/cloudtrail_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:

        if int(row["logging_enabled"]) == 0:
            alerts.append([
                row["trail_name"],
                "HIGH",
                "CloudTrail logging is disabled"
            ])

        if int(row["multi_region"]) == 0:
            alerts.append([
                row["trail_name"],
                "MEDIUM",
                "CloudTrail is not multi-region"
            ])

with open("alerts/cloudtrail_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["resource", "severity", "issue"])
    writer.writerows(alerts)

print("CloudTrail rule-based alerts generated.")
