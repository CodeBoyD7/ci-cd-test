from app.main import greet, health


def test_health_returns_ok():
    result = health()

    assert result["status"] == "ok"
    assert result["service"] == "production-engineering-lab"
    assert result["version"] == "1.0.0"


def test_greet():
    assert greet("Vasu") == "Hello, Vasu!"
