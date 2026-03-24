from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/move", methods=["POST"])
def move():
    try:
        data = request.get_json()
        fen = data.get("fen")

        if not fen:
            return jsonify({"error": "No FEN"}), 400

        r = requests.post(
            "https://chess-api.com/v1",
            json={"fen": fen},
            timeout=10
        )

        return jsonify(r.json())

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def home():
    return "Chess Proxy OK"
