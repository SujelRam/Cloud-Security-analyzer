import csv

alerts = []

with open("processed/sg_features.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:

        if int(row["open_ssh"]) == 1:
            alerts.append([
                row["sg_id"],
                "HIGH",
                "Security Group allows SSH (22) from anywhere"
            ])

        if int(row["open_rdp"]) == 1:
            alerts.append([
                row["sg_id"],
                "HIGH",
                "Security Group allows RDP (3389) from anywhere"
            ])

        if int(row["open_all_ports"]) == 1:
            alerts.append([
                row["sg_id"],
                "CRITICAL",
                "Security Group allows all ports from anywhere"
            ])

with open("alerts/sg_alerts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["resource", "severity", "issue"])
    writer.writerows(alerts)

print("Security Group rule-based alerts generated.")
