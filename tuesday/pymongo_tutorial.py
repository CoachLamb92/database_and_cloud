import pymongo

client = pymongo.MongoClient()
db = client["starwars"]

luke = db.characters.find_one({"name": "Luke Skywalker"})
# print(luke)

droids = db.characters.find({"species.name": "Droid"})
for droid in droids:
    print(droid["name"])

# avg height of female characters
avg_female_height = db.characters.aggregate([
    {"$match": {"gender": "female"}},
    {"$group": {"_id": "gender", "avg_height": {"$avg": "$height"}}}
])
print(avg_female_height.next())