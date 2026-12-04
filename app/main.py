def health():
    return {"status": "ok", "service": "production-engineering-lab", "version": "1.0.0"}


def greet(name: str) -> str:
    return f"Hello, {name}!"
