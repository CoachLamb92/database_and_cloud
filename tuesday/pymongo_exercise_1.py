import pymongo

client = pymongo.MongoClient()
db = client["starwars"]

# Find the height of Darth Vader, only return results for the name and the height.
darth_vader = db.characters.find_one({"name": "Darth Vader"})
darth_vader_height = darth_vader["height"]

# Find all characters with yellow eyes, only return results for the names of the characters.
yellow_eyes = db.characters.find({"eye_color": "yellow"})
yellow_eyes_names = [char["name"] for char in yellow_eyes]

# Find male characters. Limit your results to only show the first 3.
males = db.characters.find({"gender": "male"}).limit(3)

# Find the names of all the humans whose homeworld is Alderaan.
alderaan_humans = db.characters.find({"species.name": "Human", "homeworld.name": "Alderaan"})
alderaan_human_names = [a["name"] for a in alderaan_humans]
