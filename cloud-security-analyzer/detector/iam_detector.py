import csv

alerts = []

with open("processed/iam_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:

        if int(row["inactive"]) == 1:
            alerts.append([
                row["username"],
                "MEDIUM",
                "Inactive IAM user detected"
            ])

        if int(row["over_privileged"]) == 1:
            alerts.append([
                row["username"],
                "HIGH",
                "Over-privileged IAM user (Admin access)"
            ])

        if int(row["num_policies"]) >= 3:
            alerts.append([
                row["username"],
                "MEDIUM",
                "User has multiple attached policies"
            ])

        if int(row["max_access_key_age"]) > 90:
            alerts.append([
                row["username"],
                "HIGH",
                "Old access key detected (>90 days)"
            ])

with open("alerts/iam_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["resource", "severity", "issue"])
    writer.writerows(alerts)

print("Enhanced IAM rule-based alerts generated.")
