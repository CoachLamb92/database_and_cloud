import boto3
import json
import os
import pandas as pd


with open("thursday/s3_and_boto3/temp_fish.csv", "r") as f:
    fish_df = pd.read_csv(f)
print(fish_df)
upload_fish_key = "se-data-folder/morgan/fish/morgan-fish-market.csv"
mean_fish_values = fish_df.groupby("Species").mean()
print(mean_fish_values)
# folder_from_cwd = (os.path.dirname(__file__).split(os.getcwd())[-1])

fish_filename = "mean_fish_values.csv"

file_path = f'{fish_filename}'
mean_fish_values.to_csv(file_path)