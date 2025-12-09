import sys
from pathlib import Path

# Add backend folder to Python path
BACKEND_PATH = Path(__file__).resolve().parent.parent / "backend"
sys.path.append(str(BACKEND_PATH))

from app import app  # import Flask app

def test_health_check():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
