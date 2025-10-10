db.characters.find({name: "Darth Vader"}, {\_id: 1, name: 1})

db.createCollection("starships")

db.starships.insertOne({
name: "TIE Advanced x1",
model: "Twin Ion Engine Advanced x1",
manufacturer: "Sienar Fleet Systems",
length: 9.2,
max_atmosphering_speed: 1200,
crew: 1,
passengers: 0,
pilot: ObjectId('68e3c42cc0047ce153a33b67')
})

db.starships.aggregate([
{ $lookup: {
from: "characters",
localField: "pilot",
foreignField: "_id",
as: "matched_pilot"
} }
])

db.starships.insertOne({
name: "Millenium Falcon",
model: "YT-1300 Light Freighter",
manufacturer: "Corellian Engineering Corporation",
length: 34.37,
max_atmosphering_speed: 1050,
crew: 4,
passengers: 6,
pilot: [
ObjectId('68e3c42cc0047ce153a33b66'),
ObjectId('68e3c42cc0047ce153a33b25'),
ObjectId('68e3c42cc0047ce153a33b5c'),
ObjectId('68e3c42cc0047ce153a33b4a')
]
})

db.starships.aggregate([
{ $lookup: {
from: "characters",
localField: "pilot",
foreignField: "_id",
as: "matched_pilot"
} },
{$project: {name: 1, model: 1, "matched_pilot.name": 1}}
])
