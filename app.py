from flask import Flask, jsonify

app = Flask(_name_)


def calculate_total(prices):
    return sum(prices)


@app.route("/")
def home():
    return jsonify(message="Welcome to ShopKart")


if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
