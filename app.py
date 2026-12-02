import json
import os
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient

app = Flask(__name__)
client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))
collection = client["todo_db"]["items"]


@app.route("/api")
def api():
    with open("data.json") as f:
        return jsonify(json.load(f))


@app.route("/todo")
def todo():
    return render_template("todo.html")


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form
    name = data.get("itemName")
    description = data.get("itemDescription")
    if not name or not description:
        return jsonify({"error": "itemName and itemDescription are required"}), 400
    collection.insert_one({"itemName": name, "itemDescription": description})
    return jsonify({"message": "Item saved"}), 201


if __name__ == "__main__":
    app.run(debug=True)