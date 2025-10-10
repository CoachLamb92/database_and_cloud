- id name age email
- 1ﾠAliceﾠ28ﾠalice@email.com
- 2ﾠBobﾠ34ﾠbob@email.com
- 3ﾠCarolﾠ42ﾠcarol@email.com
- 4ﾠDavidﾠ31ﾠdavid@email.com

#### How would you find all users over age 30? Describe in plain English (no SQL needed yet).

- Add every record where the age column is greater than 30 to a list of desired records

#### Extension - write an SQL query to do it

- SELECT \* FROM table WHERE age > 30;

[
{ "id": 1, "name": "Alice", "age": 28, "email": "alice@email.com" },
{ "id": 2, "name": "Bob", "age": 34, "email": "bob@email.com", "hobbies": ["cycling", "gaming"] },
{ "id": 3, "name": "Carol", "age": 42 },
{ "id": 4, "name": "David", "age": 31, "address": { "city": "London", "postcode": "E1 6AN" } }
]

#### If we want to add hobbies for Bob, or an address for David, how does NoSQL handle it differently from SQL?

if isinstance(data, str):
data = json.loads(data)

for item in data:
if item["name"] == "Bob":
item["hobbies"].append("new_hobby"):
if item["name"] == "David":
item["address] = {"city": "new_city", "postcode": "new_postcode"}
