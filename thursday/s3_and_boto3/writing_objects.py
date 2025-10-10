import boto3
from pprint import pprint
import json

# Create a connection to AWS
s3_client = boto3.client("s3")
bucket_list = s3_client.list_buckets()

# # Try to read the contents of the data-eng-resources bucket
# objects = s3_client.list_objects(Bucket="data-eng-resources")
# files = [x["Key"] for x in objects["Contents"] if ("." in x["Key"]) and ("do-not-use" not in x["Key"])]

dict_to_upload = {
    "name": "Morgan",
    "stream": "Data",
    "status": 1
}

# with open("thursday/s3_and_boto3/morgan_data.json", "w") as f:
#     json.dump(dict_to_upload, f)

# s3_client.put_object(
#     Bucket="data-eng-resources",
#     Key="python/chatbot-intent.json"
# )

bucket_name="data-eng-resources"
s3_client.upload_file(
    Filename="thursday/s3_and_boto3/morgan_data.json",
    Bucket=bucket_name,
    Key="se-data-folder/morgan/morgan_data.json"
)
