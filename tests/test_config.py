from app.config import settings


def test_default_app_env_exists():
    assert settings.app_env in {"development", "test", "production"}


def test_default_model_name_exists():
    assert isinstance(settings.model_name, str)
    assert len(settings.model_name) > 0


def test_langsmith_project_name():
    assert settings.langsmith_project == "langchain-structured-data-extraction-api"