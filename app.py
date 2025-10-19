#Day 4
# REST API using Flask
from flask import Flask, jsonify, request
app = Flask(__name__)
#using dictionary list
users = [
    {"id":1, "name":"Koushiki", "email":"koushikiverma19@gmail.com"},
    {"id":2, "name":"Riya", "email":"riyaverma@gmail.com"},
    {"id":3, "name":"Bhakti", "email":"bhaktu1234@gmail.com"}
]

#Home route
@app.route('/')
def home():
    return "Welcome to the Flask REST API Home Page!"

#Getting all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

#Getting a single user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u["id"]==user_id), None)
    if user:
        return jsonify(user)
    return jsonify({"Error": "User not found"}), 404

# Adding a new user(using POST)
@app.route('/users', methods=['POST'])
def add_user():
    new_user = request.get_json()
    new_user["id"] = users[-1]["id"] + 1 if users else 1
    users.append(new_user)
    return jsonify(new_user), 201

#Updating user information(using PUT)
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"Error" : "User not Found"}), 404
    updated_data = request.get_json()
    user.update(updated_data)
    return jsonify(user)

#Deleing or removing user(Using DELETE)
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    users = [u for u in users if u["id"]!=user_id]
    return jsonify({"Message": "User Deleted Successfully!!"})

if __name__ == '__main__':
    app.run(debug=True)