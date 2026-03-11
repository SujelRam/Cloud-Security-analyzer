import json
import csv

with open("data/sg_data.json", "r") as f:
    sg_data = json.load(f)

rows = []

for sg in sg_data:
    open_ssh = 0
    open_rdp = 0
    open_all = 0

    for rule in sg["inbound_rules"]:
        cidr = rule["cidr"]
        from_p = rule["from_port"]
        to_p = rule["to_port"]

        if cidr == "0.0.0.0/0":
            if from_p == 22 or to_p == 22:
                open_ssh = 1
            if from_p == 3389 or to_p == 3389:
                open_rdp = 1
            if from_p is None and to_p is None:
                open_all = 1

    # Risk scoring
    risk = 10
    if open_ssh:
        risk += 40
    if open_rdp:
        risk += 40
    if open_all:
        risk += 30

    risk = min(risk, 100)

    rows.append([
        sg["sg_id"],
        sg["sg_name"],
        open_ssh,
        open_rdp,
        open_all,
        risk
    ])

with open("processed/sg_features.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "sg_id",
        "sg_name",
        "open_ssh",
        "open_rdp",
        "open_all_ports",
        "risk_score"
    ])
    writer.writerows(rows)

print("Security Group features processed successfully.")
