from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify({"name": "codeguardian-demo", "status": "ok"})

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    return app