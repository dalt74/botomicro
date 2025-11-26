import boto3
from botocore.config import Config

import json
import os
import sys

endpoint = sys.argv[1]
access_key = sys.argv[2]
secret_key = sys.argv[3]
bucket = sys.argv[4]
rule = json.loads(sys.argv[5]) if len(sys.argv) > 5 else None
xargs = dict()

if len(sys.argv) > 6:
    xargs["VersionId"] = sys.argv[6]

client = boto3.client(
    's3',
    endpoint_url=endpoint,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    use_ssl=False,
    config=Config(retries={"max_attempts":0}),
)

if rule is not None:
    p = client.put_bucket_lifecycle(Bucket=bucket, LifecycleConfiguration={'Rules':[rule]})
else:
    p = client.delete_bucket_lifecycle(Bucket=bucket)

print("Changed: %s" % bucket, file=sys.stderr)
