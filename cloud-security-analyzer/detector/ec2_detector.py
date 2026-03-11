import csv

alerts = []

with open("processed/ec2_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:

        if int(row["public_ip"]) == 1:
            alerts.append([
                row["instance_id"],
                "HIGH",
                "EC2 instance has a public IP address"
            ])

        if int(row["open_risky_ports"]) == 1:
            alerts.append([
                row["instance_id"],
                "HIGH",
                "EC2 security group allows open SSH/RDP"
            ])

        if int(row["idle_instance"]) == 1:
            alerts.append([
                row["instance_id"],
                "LOW",
                "Idle EC2 instance detected"
            ])

with open("alerts/ec2_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["resource", "severity", "issue"])
    writer.writerows(alerts)

print("EC2 rule-based alerts generated.")
