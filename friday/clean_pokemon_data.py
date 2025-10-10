import pandas as pd
import os
import csv
import re

def clean_pokemon_data():

    # Read csv into dataframe
    df = pd.read_csv("friday/pokemon.csv")

    # Replace NaN values with "None" strings to maintain column typing
    df["Type 2"] = df["Type 2"].fillna("None")

    # Make regex matching the dataset's Mega evolution format
    pattern = r'\w+Mega \w*'

    # Returns series of boolean values for pattern matches in Name column
    match = df.Name.str.match(pattern)

    # Removes all rows where there was a match
    df = df[~match]

    pokemon_to_delete = [
        "KyogrePrimal Kyogre",
        "GroudonPrimal Groudon",
        "DarmanitanZen Mode",
        "KeldeoResolute Forme",
        "MeloettaPirouette Forme",
        "MeowsticFemale",
        "PumpkabooSmall Size",
        "PumpkabooLarge Size",
        "PumpkabooSuper Size",
        "GourgeistSmall Size",
        "GourgeistLarge Size",
        "GourgeistSuper Size",
        "AegislashShield Forme"
    ]

    # Drops all data listed in the array above
    for pokemon in pokemon_to_delete:
        x = df.index[df["Name"] == pokemon]
        df.drop(index=x, inplace=True)

    # Renames data
    df.replace(to_replace="AegislashBlade Forme", value="Aegislash", inplace=True)
    df.replace(to_replace="KeldeoOrdinary Forme", value="Keldeo", inplace=True)
    df.replace(to_replace="MeowsticMale", value="Meowstic", inplace=True)
    df.replace(to_replace="DarmanitanStandard Mode", value="Darmanitan", inplace=True)
    
    return df

# df = clean_pokemon_data()
# df.to_csv("friday/cleaned_pokemon.csv")