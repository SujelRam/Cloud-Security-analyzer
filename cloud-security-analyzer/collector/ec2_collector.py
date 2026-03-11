import boto3
import json
from datetime import datetime, timezone

ec2 = boto3.client("ec2")

instances_data = []

reservations = ec2.describe_instances()["Reservations"]

for res in reservations:
    for inst in res["Instances"]:
        instance_id = inst["InstanceId"]
        state = inst["State"]["Name"]
        launch_time = inst["LaunchTime"]
        public_ip = inst.get("PublicIpAddress")
        sg_ids = [sg["GroupId"] for sg in inst.get("SecurityGroups", [])]

        instances_data.append({
            "instance_id": instance_id,
            "state": state,
            "launch_time": launch_time.isoformat(),
            "public_ip": True if public_ip else False,
            "security_groups": sg_ids
        })

with open("data/ec2_data.json", "w") as f:
    json.dump(instances_data, f, indent=4)

print("EC2 metadata collected successfully.")
