import boto3
from botocore.config import Config

import os
import sys

endpoint = sys.argv[1]
access_key = sys.argv[2]
secret_key = sys.argv[3]

client = boto3.client(
    's3',
    endpoint_url=endpoint,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    use_ssl=False,
    config=Config(retries={"max_attempts":0}),
)

p = client.list_buckets()

for o in p.get("Buckets", []):
    print("%s" % (o["Name"]))
