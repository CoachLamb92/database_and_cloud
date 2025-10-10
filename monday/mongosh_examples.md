### use starwars

This selects the database for use

### db["characters"]

This tells us to use the collection "characters"

### db["characters"].insertOne({key1: "value1", key2: value2}) OR:

    db["characters"].insertOne({
        key1: "value1",
        key2: value2
    })

This inserts one record into the collection

### db["characters"].insertMany([{key1: "value1"}, {key2: value2}]) OR:

    db["characters"].insertMany([
        {
            key1: "value1"
        },
        {
            key2: value2
        }
    ])

This inserts many records into the collection

### db["characters"].find({eye_color: "brown"}, {name: 1, eye_color: 1})

This finds all records where eye_color is equal to "brown", then only display the name and eye_color key-value pairs

### db["characters"].find({"films.title": {$in: ["The Force Awakens", "The Last Jedi", "The Rise of Skywalker"]}}, {name: 1, "films.title": 1})

    db["characters"].find({
        "films.title": {
            $in: ["The Force Awakens", "The Last Jedi", "The Rise of Skywalker"]
        }
    }, {name: 1, "films.title": 1})

This finds all records where the title in the films object matches to any of the values found in the list following $in

### db["characters"].find({"films.title": {$in: ["The Force Awakens", "The Last Jedi", "The Rise of Skywalker"]}, eye_color: "brown"}, {name: 1, "films.title": 1})

    db["characters"].find({
        "films.title": {
            $in: ["The Force Awakens", "The Last Jedi", "The Rise of Skywalker"]
        },
        eye_color: "brown"
    },
        {name: 1, "films.title": 1}
    )

This finds all records that fulfils both the films.title and eye_color criteria

### db.characters.updateMany({height: "unknown"}, {$unset: {height: ""}})

    db.characters.updateMany(
        {
            height: "unknown"
        },
        {
            $unset: {height: ""}
        }
    )

### db.characters.updateMany({}, [{$set: {height: {$toInt: "$height"}}}])

    db.characters.updateMany(
        {},
        [{$set: {height: {$toInt: "$height"}}}]
    )

### db.characters.aggregate([{$group:{_id: "$homeworld.name", maxHeight: { $max: "$height" }}}])

    db.characters.aggregate(
        [
            {
            $group:
                {
                _id: "$homeworld.name",
                maxHeight: {$max: "$height"}
                }
            }
        ]
    )

### db.characters.distinct("species.name")

Returns array of distinct values in "species.name"

### db.characters.countDocuments({"species.name": "Human"})

Returns number of "Human" values in "species.name"
