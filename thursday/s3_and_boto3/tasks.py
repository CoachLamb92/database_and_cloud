"""
1. Work out how to read a csv (e.g. "python/happiness-2019.csv"), make sure the output is the actual contents of the file.
2. Bring that csv into pandas as a dataframe
3. Upload a basic dataframe to your folder in our "data-eng-resources" bucket. Note you will need to convert it to a csv and then make it uploadable to s3
4. Read the "python/fish-market.csv" data, transform it (average data by species), write the data back to s3 inside your folder ("se-data-folder/yourname/fish/yourname-fish-market.csv")
5. If you finish this feel free to log off for the day or you can try deploy MySQL 8 on an ec2 instance. 
"""
import boto3
import json
import os
import pandas as pd

def get_csv(s3_client, bucket, key):
    s3_object = s3_client.get_object(
        Bucket=bucket,
        Key=key
    )
    response_body = s3_object["Body"]
    return response_body

def upload_dataframe_as_csv(data, folders, filename):
    # Convert to pandas dataframe
    my_pokemon_df = pd.DataFrame(data)

    file_path = f'{folders}/{filename}'
    my_pokemon_df.to_csv(file_path)

    # Upload file to bucket
    s3_client.upload_file(
        Filename=file_path,
        Bucket=bucket,
        Key=f"se-data-folder/morgan/{filename}"
    )

# Create a connection to AWS
s3_client = boto3.client("s3")

bucket = "data-eng-resources"
"""
key_1 = "python/happiness-2019.csv"

# Read a csv (e.g. "python/happiness-2019.csv"), make sure the output is the actual contents of the file.
response_body = get_csv(s3_client, bucket, key_1)

# Bring that csv into pandas as a dataframe
df_body = pd.read_csv(response_body)

pokemon_data = {
    "pokemon": ["pikachu", "squirtle", "tangela", "charmander", "dratini", "machop", "umbreon"],
    "type": ["Electric", "Water", "Grass", "Fire", "Dragon", "Fighting", "Dark"]
}
"""
folder_from_cwd = (os.path.dirname(__file__).split(os.getcwd())[-1])
"""
pokemon_filename = "my_pokemon.csv"

# Upload a basic dataframe to your folder in our "data-eng-resources" bucket. Note you will need to convert it to a csv and then make it uploadable to s3
upload_dataframe_as_csv(pokemon_data, folder_from_cwd, pokemon_filename)
"""
key_2 = "python/fish-market.csv"

fish_response = get_csv(s3_client, bucket, key_2)
with open("thursday/s3_and_boto3/temp_fish.csv", "w") as f:
    f.write(fish_response.read().decode("utf-8"))
fish_df = pd.read_csv(fish_response)
upload_fish_key = "se-data-folder/morgan/fish/morgan-fish-market.csv"
mean_fish_values = fish_df.groupby("Species").mean()
print(mean_fish_values)
fish_filename = "mean_fish_values.csv"

file_path = f'{folder_from_cwd}/{fish_filename}'
mean_fish_values.to_csv(file_path)

# Upload file to bucket
s3_client.upload_file(
    Filename=file_path,
    Bucket=bucket,
    Key=f"se-data-folder/morgan/{fish_filename}"
)