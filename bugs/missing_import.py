from flask import Flask, jsonify

# Bug : `import os` manquant -> NameError au démarrage
PORT = int(os.environ.get("APP_PORT", "5000"))
app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="hello from iow-target")


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
