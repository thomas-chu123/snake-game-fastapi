import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "FastAPI 貪吃蛇遊戲" in response.text

def test_game_page():
    response = client.get("/game")
    assert response.status_code == 200
    assert "貪吃蛇遊戲" in response.text

def test_app_import():
    """Test that the app imports correctly"""
    from main import app
    assert app is not None
    assert hasattr(app, 'routes')

def test_api_score():
    response = client.get("/api/score/test_player")
    assert response.status_code == 200
    data = response.json()
    assert "score" in data