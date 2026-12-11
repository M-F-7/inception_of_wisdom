import os

from flask import Flask, jsonify

PORT = int(os.environ.get("APP_PORT", "5000"))
# Bug : variable d'environnement absente du compose -> KeyError au démarrage
GREETING = os.environ["APP_GREETING"]
app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message=GREETING)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
