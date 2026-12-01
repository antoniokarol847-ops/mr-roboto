import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status":"ONLINE","name":"Roboto 2010","squadra":"5 giocatori"})

@app.route("/chat")
def chat():
    msg = request.args.get("msg","heyy")
    return jsonify({"tu":msg,"roboto":"heyy guyz wazzup xD lol - sono ONLINE!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
