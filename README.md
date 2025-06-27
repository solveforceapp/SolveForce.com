# SOLVEFORCE.COM

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

## Running Tests

Install the Python dependencies and run the test suite:

```bash
pip install -r requirements.txt
pytest -q
```

The `requirements.txt` file includes `PyYAML`, which provides the `yaml` module required by the tests.

If `pytest` reports `ModuleNotFoundError: No module named 'yaml'`, install `PyYAML` manually and rerun the tests:

```bash
pip install pyyaml
pytest -q
```


