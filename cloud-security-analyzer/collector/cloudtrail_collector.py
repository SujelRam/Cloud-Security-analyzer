import boto3
import json

ct = boto3.client("cloudtrail")

trails_data = []

trails = ct.describe_trails()["trailList"]

for trail in trails:
    name = trail["Name"]
    multi_region = trail.get("IsMultiRegionTrail", False)

    status = ct.get_trail_status(Name=name)
    logging = status.get("IsLogging", False)

    trails_data.append({
        "trail_name": name,
        "multi_region": multi_region,
        "logging_enabled": logging
    })

with open("data/cloudtrail_data.json", "w") as f:
    json.dump(trails_data, f, indent=4)

print("CloudTrail configuration collected successfully.")
