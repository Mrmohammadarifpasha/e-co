from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(service="product-service", status="ok")

@app.route("/")
def index():
    return jsonify(service="product-service", message="Hello from product-service!")

# minimal example endpoint: list resources
@app.route("/items")
def items():
    return jsonify([{
        "id": 1,
        "name": "product-service sample item"
    }])

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
