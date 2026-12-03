

from app.main import health


def test_health_returns_ok():
    result = health()

    assert result["status"] == "ok"
    assert result["service"] == "production-engineering-lab"
    assert result["version"] == "1.0.0"
