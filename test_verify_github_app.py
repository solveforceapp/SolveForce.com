import os
import pytest
from verify_github_app import check_github_app_env


def test_env_present(monkeypatch):
    monkeypatch.setenv("APP_ID", "123")
    monkeypatch.setenv("APPLICATION_PRIVATE_KEY", "key")
    check_github_app_env()


def test_env_missing(monkeypatch):
    monkeypatch.delenv("APP_ID", raising=False)
    monkeypatch.delenv("APPLICATION_PRIVATE_KEY", raising=False)
    with pytest.raises(ValueError) as exc:
        check_github_app_env()
    assert "APP_ID" in str(exc.value)
    assert "APPLICATION_PRIVATE_KEY" in str(exc.value)
