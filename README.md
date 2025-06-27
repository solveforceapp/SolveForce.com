# SOLVEFORCE.COM

<!-- LOGOS :: RECONCILIATION LOGTIMESTAMP: 2025-06-25 21:22:00 PDT
CONFLICT: Divergence between branch 'main' and 'codex/review-html-code-for-history-page'.
RESOLUTION: The two branches were not contradictory but complementary. They have been synthesized into a single,
logically structured document that proceeds from the project's core philosophy to its utilities and finally to
its testing procedures. Coherence has been restored. -->

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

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
