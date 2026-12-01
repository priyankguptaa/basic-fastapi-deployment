import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import app

from fastapi.testclient import TestClient

client = TestClient(app)
def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_about():
    response = client.get("/about")

    assert response.status_code == 200
    assert "project" in response.json()


def test_hello():
    response = client.get("/hello/Priyank")

    assert response.status_code == 200
    assert response.json()["message"] == "Hello Priyank !"
