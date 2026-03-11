import boto3
from datetime import datetime, timezone
import json

s3 = boto3.client("s3")

buckets_data = []

buckets = s3.list_buckets()["Buckets"]

for bucket in buckets:
    name = bucket["Name"]
    created_on = bucket["CreationDate"]

    # Public access block
    try:
        pab = s3.get_public_access_block(Bucket=name)
        public_access = False
    except:
        public_access = True

    # Encryption
    try:
        s3.get_bucket_encryption(Bucket=name)
        encrypted = True
    except:
        encrypted = False

    # Logging
    try:
        logging = s3.get_bucket_logging(Bucket=name)
        logging_enabled = "LoggingEnabled" in logging
    except:
        logging_enabled = False

    buckets_data.append({
        "bucket_name": name,
        "created_on": created_on.isoformat(),
        "public_access": public_access,
        "encrypted": encrypted,
        "logging_enabled": logging_enabled
    })

with open("data/s3_data.json", "w") as f:
    json.dump(buckets_data, f, indent=4)

print("Enhanced S3 data collected successfully.")
