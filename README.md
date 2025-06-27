

## Autonomous Coding Protocol

This repository contains an Autonomous Coding Protocol, a simple module for transcoding language codes. The word
autonomous comes from the Greek *autonomos*, meaning "self-law" or "self-governing".

## Roman Codex Utilities

Scripts to parse the Roman Codex table and query its entries.

- `parse_roman_codex.js` – Converts `roman_codex_table.md` into `roman_codex.json`.
- `query_codex.js` – Look up a codex entry by Roman numeral or value. Pass `random` to select a random entry.

Example usage:

```bash
node parse_roman_codex.js
node query_codex.js III
node query_codex.js random
```

## Running Tests

Install the Python dependencies and run the test suite:

```bash
pip install -r requirements.txt
pytest -q
./run_tests.py  # optional helper script
```

The `requirements.txt` file includes `PyYAML`, which provides the `yaml` module required by the tests.
