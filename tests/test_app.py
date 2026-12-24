"""Tests for the Flask app (run in CI). python -m pytest devops/tests -q"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from app import create_app  # noqa: E402


def client():
    return create_app().test_client()


def test_health():
    assert client().get("/health").get_json() == {"status": "ok"}


def test_notes_empty_then_add():
    c = client()
    assert c.get("/notes").get_json() == []
    r = c.post("/notes", json={"text": "buy milk"})
    assert r.status_code == 201
    assert r.get_json()["text"] == "buy milk"
    assert len(c.get("/notes").get_json()) == 1


def test_add_requires_text():
    r = client().post("/notes", json={})
    assert r.status_code == 400
