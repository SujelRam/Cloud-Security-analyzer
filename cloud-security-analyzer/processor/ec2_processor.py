import json
import csv
from datetime import datetime, timezone
import boto3

ec2 = boto3.client("ec2")

with open("data/ec2_data.json", "r") as f:
    ec2_data = json.load(f)

rows = []

# Helper: check risky ports in SGs
def has_open_risky_ports(sg_ids):
    if not sg_ids:
        return 0
    sgs = ec2.describe_security_groups(GroupIds=sg_ids)["SecurityGroups"]
    for sg in sgs:
        for perm in sg.get("IpPermissions", []):
            from_p = perm.get("FromPort")
            to_p = perm.get("ToPort")
            for rng in perm.get("IpRanges", []):
                if rng.get("CidrIp") == "0.0.0.0/0":
                    if from_p in [22, 3389] or to_p in [22, 3389]:
                        return 1
    return 0

for inst in ec2_data:
    launched = datetime.fromisoformat(inst["launch_time"])
    age_days = (datetime.now(timezone.utc) - launched).days

    public_ip = 1 if inst["public_ip"] else 0
    risky_ports = has_open_risky_ports(inst["security_groups"])
    idle = 1 if inst["state"] == "stopped" and age_days > 30 else 0

    # Risk score
    risk = 10
    if public_ip:
        risk += 30
    if risky_ports:
        risk += 40
    if idle:
        risk += 20
    risk = min(risk, 100)

    rows.append([
        inst["instance_id"],
        inst["state"],
        age_days,
        public_ip,
        risky_ports,
        idle,
        risk
    ])

with open("processed/ec2_features.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "instance_id",
        "state",
        "instance_age_days",
        "public_ip",
        "open_risky_ports",
        "idle_instance",
        "risk_score"
    ])
    writer.writerows(rows)

print("EC2 features processed successfully.")
