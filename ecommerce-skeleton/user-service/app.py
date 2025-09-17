from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(service="user-service", status="ok")

@app.route("/")
def index():
    return jsonify(service="user-service", message="Hello from user-service!")

# minimal example endpoint: list resources
@app.route("/items")
def items():
    return jsonify([{
        "id": 1,
        "name": "user-service sample item"
    }])

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
