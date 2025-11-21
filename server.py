from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

counter = 0

@app.get("/counter")
def get_counter():
    return jsonify({"value": counter})

@app.post("/counter")
def inc_counter():
    global counter
    counter += 1
    return jsonify({"value": counter})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # обязательно для Render
    app.run(host="0.0.0.0", port=port)
