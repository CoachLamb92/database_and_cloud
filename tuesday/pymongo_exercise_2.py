import pymongo

client = pymongo.MongoClient()
db = client["starwars"]

max_height = db.characters.aggregate([
    {"$group": {"_id": "tallest", "max_height": {"$max": "$height"}}}
]).next()["max_height"]

print(max_height)

tallest = db.characters.find({"height": max_height}, {"name": 1, "height": 1})

print(f"{tallest.next()["name"]}")
