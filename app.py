from flask import Flask, jsonify

app = Flask(__name__)


def calculate_total(prices):
    return sum(prices)


@app.route("/")
def home():
    return jsonify(message="Welcome to ShopKart")


if __name__ == "_main_":
    app.run(host="0.0.0.0", port=5000)
