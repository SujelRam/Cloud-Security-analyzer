import boto3
import json

ec2 = boto3.client("ec2")

sg_data = []

security_groups = ec2.describe_security_groups()["SecurityGroups"]

for sg in security_groups:
    sg_id = sg["GroupId"]
    sg_name = sg.get("GroupName", "")
    inbound_rules = []

    for perm in sg.get("IpPermissions", []):
        from_port = perm.get("FromPort")
        to_port = perm.get("ToPort")

        for ip in perm.get("IpRanges", []):
            cidr = ip.get("CidrIp")
            inbound_rules.append({
                "from_port": from_port,
                "to_port": to_port,
                "cidr": cidr
            })

    sg_data.append({
        "sg_id": sg_id,
        "sg_name": sg_name,
        "inbound_rules": inbound_rules
    })

with open("data/sg_data.json", "w") as f:
    json.dump(sg_data, f, indent=4)

print("Security Group data collected successfully.")
