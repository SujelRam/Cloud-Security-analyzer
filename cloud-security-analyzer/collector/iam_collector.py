import boto3
from datetime import datetime, timezone
import json

iam = boto3.client("iam")

users_data = []

users = iam.list_users()["Users"]

for user in users:
    username = user["UserName"]
    created_on = user["CreateDate"]

    # Attached policies
    policies = iam.list_attached_user_policies(UserName=username)
    policy_names = [p["PolicyName"] for p in policies["AttachedPolicies"]]

    # Access keys
    keys = iam.list_access_keys(UserName=username)["AccessKeyMetadata"]
    key_ages = []

    for key in keys:
        age_days = (datetime.now(timezone.utc) - key["CreateDate"]).days
        key_ages.append(age_days)

    # Password last used
    password_last_used = user.get("PasswordLastUsed")
    inactive = password_last_used is None

    users_data.append({
        "username": username,
        "created_on": created_on.isoformat(),
        "num_policies": len(policy_names),
        "policies": policy_names,
        "inactive": inactive,
        "access_key_ages": key_ages
    })

with open("data/iam_data.json", "w") as f:
    json.dump(users_data, f, indent=4)

print("Enhanced IAM data collected successfully.")
