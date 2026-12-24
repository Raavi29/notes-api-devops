"""
A tiny Flask "notes" API — the thing we containerize, test in CI, and deploy.
Kept deliberately small so the DevOps pieces (Docker, CI/CD, K8s, Terraform)
are the focus. Stores notes in memory; a /health endpoint is there for
container and Kubernetes health probes.
"""
from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    notes = []

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    @app.get("/notes")
    def list_notes():
        return jsonify(notes), 200

    @app.post("/notes")
    def add_note():
        data = request.get_json(silent=True) or {}
        text = data.get("text", "").strip()
        if not text:
            return jsonify(error="text is required"), 400
        note = {"id": len(notes) + 1, "text": text}
        notes.append(note)
        return jsonify(note), 201

    return app


if __name__ == "__main__":
    # 0.0.0.0 so the app is reachable from outside the container.
    create_app().run(host="0.0.0.0", port=5000)
