import csv

alerts = []

# ---- IAM Compliance ----
with open("processed/iam_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["over_privileged"]) == 1:
            alerts.append([
                "IAM",
                row["username"],
                "CIS 1.3",
                "IAM user has administrative privileges"
            ])

# ---- S3 Compliance ----
with open("processed/s3_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["is_public"]) == 1:
            alerts.append([
                "S3",
                row["bucket_name"],
                "CIS 2.1",
                "S3 bucket allows public access"
            ])
        if int(row["encrypted"]) == 0:
            alerts.append([
                "S3",
                row["bucket_name"],
                "CIS 2.2",
                "S3 bucket encryption is disabled"
            ])

# ---- Network Compliance ----
with open("processed/sg_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["open_ssh"]) == 1:
            alerts.append([
                "Network",
                row["sg_id"],
                "CIS 4.1",
                "Security Group allows SSH from anywhere"
            ])

with open("alerts/compliance_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "service",
        "resource",
        "cis_rule",
        "issue"
    ])
    writer.writerows(alerts)

print("Compliance (CIS-like) checks completed.")
