from database import Database

db = Database()

db.create_table("users", [
    {"name": "id", "type": "INT", "constraints": ["PRIMARY_KEY"]},
    {"name": "name", "type": "TEXT"},
])

users = db.get_table("users")

users.insert([1, "Rehema"])
users.insert([2, "Shammah"])

print(users.select())
