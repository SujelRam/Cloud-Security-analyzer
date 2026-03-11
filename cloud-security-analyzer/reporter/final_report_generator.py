import csv
import os

final_alerts = []

def load_alerts(file_path, source):
    if not os.path.exists(file_path):
        return
    with open(file_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            severity = row.get("severity", "LOW")
            if severity == "HIGH":
                score = 90
            elif severity == "MEDIUM":
                score = 60
            else:
                score = 20

            final_alerts.append([
                source,
                row.get("resource", row.get("bucket_name", row.get("username", "unknown"))),
                severity,
                score,
                row.get("issue", row.get("anomaly_label", "Anomaly detected"))
            ])

# Rule-based alerts
load_alerts("alerts/s3_alerts.csv", "S3 Rule")
load_alerts("alerts/iam_alerts.csv", "IAM Rule")
load_alerts("alerts/ec2_alerts.csv", "EC2 Rule")
load_alerts("alerts/sg_alerts.csv", "Security Group Rule")
load_alerts("alerts/cloudtrail_alerts.csv", "CloudTrail Rule")
load_alerts("alerts/compliance_alerts.csv", "Compliance")

# ML-based alerts
load_alerts("alerts/s3_ml_alerts.csv", "S3 ML")
load_alerts("alerts/iam_ml_alerts.csv", "IAM ML")

# Write final report
with open("reports/final_security_report.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "source",
        "resource",
        "severity",
        "risk_score",
        "description"
    ])
    writer.writerows(final_alerts)

print("Final security report generated successfully.")

