from flask import Flask, request, jsonify
from database import Database

app = Flask(__name__)


# Initialize database

db = Database()

db.create_table("users", [
    {"name": "id", "type": "INT", "constraints": ["PRIMARY_KEY"]},
    {"name": "name", "type": "TEXT"}
])

users_table = db.get_table("users")



# CREATE user

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    user_id = data["id"]
    name = data["name"]

    users_table.insert([user_id, name])
    return jsonify({"message": "User created"}), 201



# READ users

@app.route("/users", methods=["GET"])
def get_users():
    users = users_table.select()
    return jsonify(users), 200



# DELETE user

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    users_table.delete(("id", user_id))
    return jsonify({"message": "User deleted"}), 200



# Run app

if __name__ == "__main__":
    app.run(debug=True)
