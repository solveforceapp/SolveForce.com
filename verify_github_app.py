"""Verify required GitHub application environment variables."""

import os

REQUIRED_VARS = ["APP_ID", "APPLICATION_PRIVATE_KEY"]


def check_github_app_env() -> None:
    """Ensure all required environment variables are present."""
    missing = [var for var in REQUIRED_VARS if not os.getenv(var)]
    if missing:
        vars_list = ", ".join(missing)
        raise ValueError(f"Missing required environment variables: {vars_list}")


if __name__ == "__main__":
    check_github_app_env()
    print("Environment verified.")
