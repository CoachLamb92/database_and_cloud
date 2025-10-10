import boto3

# Create a connection to AWS
s3_client = boto3.client("s3")

bucket_name="data-eng-resources"
s3_client.upload_file(
    Filename="friday/cleaned_pokemon.csv",
    Bucket=bucket_name,
    Key="se-data-folder/morgan/cleaned_pokemon.csv"
)
