import urllib.request, json 
import pymongo

client = pymongo.MongoClient()
db = client["starwars"]
db.starships.drop()

def get_starships() -> None:
    my_url = "https://swapi.dev/api/starships/" 
    all_ships = []
    while True:
        try:
            with urllib.request.urlopen(my_url) as url:
                data = json.loads(url.read().decode())
        except Exception as e:
            raise e
        all_ships.extend(data["results"])
        if not data["next"]:
            break
        my_url = data["next"]
    return all_ships

def url_to_object_id(ships: list) -> None:
    for ship in ships:
        new_pilots = []
        for pilot in ship["pilots"]:
            try:
                with urllib.request.urlopen(pilot) as url:
                    data = json.loads(url.read().decode())
            except Exception as e:
                raise e
            name = data["name"]
            pilot_object = db.characters.find_one({"name": name}, {"_id":1 , "name": 1})
            new_pilots.append(pilot_object["_id"])
        ship["pilots"] = new_pilots

try:
    ships = get_starships()
    url_to_object_id(ships)
    db.starships.insert_many(ships)
except Exception as e:
    raise e

