from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# ✅ Safe file path (IMPORTANT FIX)
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "data.json")

# Load JSON safely
def load_data():
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except:
        return {}

@app.route("/")
def home():
    return jsonify({
        "status": "API Running",
        "usage": "/lookup?number=9876543210"
    })

@app.route("/lookup")
def lookup():
    data = load_data()
    number = request.args.get("number")

    if not number:
        return jsonify({"status": "error", "message": "number required"})

    if number in data:
        return jsonify({
            "status": "success",
            "number": number,
            "data": data[number]
        })

    return jsonify({"status": "not_found"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)