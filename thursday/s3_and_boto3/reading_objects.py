import boto3
from pprint import pprint
import json

# Create a connection to AWS
s3_client = boto3.client("s3")
bucket_list = s3_client.list_buckets()

# Try to read the contents of the data-eng-resources bucket
objects = s3_client.list_objects(Bucket="data-eng-resources")
files = [x["Key"] for x in objects["Contents"] if ("." in x["Key"]) and ("do-not-use" not in x["Key"])]

"""
['big-data/Adventure Works/employees.csv',
 'big-data/Adventure Works/people.csv',
 'big-data/Adventure Works/salespeople.csv',
 'big-data/Adventure Works/territories.csv',
 'big-data/CAT.csv',
 'big-data/TSLA.csv',
 'python/chatbot-intent.json',
 'python/fish-market-mon.csv',
 'python/fish-market-tues.csv',
 'python/fish-market.csv',
 'python/happiness-2019.csv',
 'vgsales/vgsales.csv']
"""
s3_object = s3_client.get_object(
    Bucket="data-eng-resources",
    Key="python/chatbot-intent.json"
)
output = json.loads(s3_object["Body"].read())

pprint(output)