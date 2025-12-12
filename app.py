from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Grocery App Backend Running Successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

# In-memory store for groceries
groceries = [
    {"id": 1, "name": "Milk", "quantity": 2},
    {"id": 2, "name": "Eggs", "quantity": 12}
]

# Get all groceries
@app.route("/groceries", methods=["GET"])
def get_groceries():
    return jsonify(groceries)

# Get single grocery by id
@app.route("/groceries/<int:id>", methods=["GET"])
def get_grocery(id):
    item = next((g for g in groceries if g["id"] == id), None)
    if item:
        return jsonify(item)
    return {"error": "Item not found"}, 404

# Add new grocery
@app.route("/groceries", methods=["POST"])
def add_grocery():
    data = request.json
    new_id = max(g["id"] for g in groceries) + 1 if groceries else 1
    data["id"] = new_id
    groceries.append(data)
    return jsonify(data), 201

# Update grocery
@app.route("/groceries/<int:id>", methods=["PUT"])
def update_grocery(id):
    item = next((g for g in groceries if g["id"] == id), None)
    if not item:
        return {"error": "Item not found"}, 404
    data = request.json
    item.update(data)
    return jsonify(item)

# Delete grocery
@app.route("/groceries/<int:id>", methods=["DELETE"])
def delete_grocery(id):
    global groceries
    groceries = [g for g in groceries if g["id"] != id]
    return {"message": "Deleted successfully"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
