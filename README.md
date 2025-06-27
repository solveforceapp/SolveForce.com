# SOLVEFORCE.COM

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

## Running Tests

Install the Python dependencies and run the test suite:

```bash
pip install -r requirements.txt
pytest -q
```

The `requirements.txt` file includes `PyYAML`, which provides the `yaml` module required by the tests.
If you encounter `ModuleNotFoundError` or other dependency errors when running
`pytest`, see the [Interactive Pytest Guide](interactive_pytest_guide.html) for
troubleshooting steps.

## Autonomous Coding Protocol

This repository contains an **Autonomous Coding Protocol**, a simple module for
transcoding language codes. The term *autonomous* comes from the Greek word
*autonomos*, meaning "self-law" or "self-governing".


