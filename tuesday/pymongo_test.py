import pymongo

client = pymongo.MongoClient()
db = client["starwars"]

ships = db.starships.find({})

for s in ships:
    print(s["pilots"])
