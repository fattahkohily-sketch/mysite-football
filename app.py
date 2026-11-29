import os, requests
from flask import Flask, render_template, jsonify
app = Flask(__name__)
TOKEN = "10ca16265687494d9ffb90063d782780"
HEADERS = {"X-Auth-Token": TOKEN}
BASE = "https://api.football-data.org/v4"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/matches")
def matches():
    try:
        r = requests.get(f"{BASE}/matches", headers=HEADERS, params={"limit": 20}, timeout=10)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"matches": [], "error": str(e)})

@app.route("/api/standings/<code>")
def standings(code):
    try:
        r = requests.get(f"{BASE}/competitions/{code}/standings", headers=HEADERS, timeout=10)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
