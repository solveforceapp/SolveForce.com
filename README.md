# SOLVEFORCE.COM

This repository contains various codex utilities and testing scripts. To run tests, execute:

```bash
pytest -q
```

Some workflows require a GitHub application for authentication. Set the following environment variables before running scripts that depend on GitHub app credentials:

- `APP_ID`
- `APPLICATION_PRIVATE_KEY`

You can verify these variables are present by running `verify_github_app.py`.
