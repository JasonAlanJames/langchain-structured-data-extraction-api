from pathlib import Path


def test_gitignore_excludes_env_file():
    gitignore = Path(".gitignore").read_text()

    assert ".env" in gitignore
    assert "!.env.example" in gitignore


def test_gitignore_excludes_virtual_environment():
    gitignore = Path(".gitignore").read_text()

    assert ".venv/" in gitignore
    assert "venv/" in gitignore


def test_gitignore_excludes_credentials():
    gitignore = Path(".gitignore").read_text()

    assert "*.pem" in gitignore
    assert "*.key" in gitignore
    assert "credentials.json" in gitignore
    assert "token.json" in gitignore