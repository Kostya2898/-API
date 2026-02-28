from flask import Flask, jsonify
import requests

app = Flask(__name__)

URL = "https://api.coindesk.com/v1/bpi/currentprice.json"

@app.route("/")
def home():
    return "Crypto API працює"

@app.route("/crypto")
def crypto():
    response = requests.get(URL)
    data = response.json()

    result = {
        "USD": data["bpi"]["USD"]["rate"],
        "EUR": data["bpi"]["EUR"]["rate"],
        "GBP": data["bpi"]["GBP"]["rate"]
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)