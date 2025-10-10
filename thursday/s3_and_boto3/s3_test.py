import boto3
from pprint import pprint


# Create a connection to AWS
s3_client = boto3.client("s3")
bucket_list = s3_client.list_buckets()

print("BUCKET LIST:")
# Try to loop through the buckets and make the output look nicer
for bucket in bucket_list["Buckets"]:
    print(bucket["Name"])
print()

# Try to read the contents of the data-eng-resources bucket
objects = s3_client.list_objects(Bucket="data-eng-resources")
files = [x["Key"] for x in objects["Contents"] if ("." in x["Key"]) and ("do-not-use" not in x["Key"])]

print("OBJECT LIST:")
pprint(files)
