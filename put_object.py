import boto3
from botocore.config import Config

import os
import sys

endpoint = sys.argv[1]
access_key = sys.argv[2]
secret_key = sys.argv[3]
bucket = sys.argv[4]
obj = sys.argv[5]
filename = sys.argv[6]

client = boto3.client(
    's3',
    endpoint_url=endpoint,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    use_ssl=False,
    config=Config(retries={"max_attempts":0}),
)

try:
    client.create_bucket(Bucket=bucket)
except Exception as err:
    print("Bucket create failed, ignoring", file=sys.stderr)

with open(filename, 'rb') as f:
    p = client.put_object(
        Bucket=bucket, Key=obj,
        Body=f,
    )

print("Uploaded %s/%s from %s" % (bucket, obj, filename), file=sys.stderr)
