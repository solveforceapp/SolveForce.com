# SOLVEFORCE.COM

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

## Roman Codex Utilities

This repository includes scripts to parse the Roman Codex table and query its entries.

- **parse_roman_codex.js** – Converts `roman_codex_table.md` into `roman_codex.json`.
- **query_codex.js** – Look up a codex entry by Roman numeral or value. Pass `random` to select a random entry.

Example:

```bash
node parse_roman_codex.js
node query_codex.js III
node query_codex.js random
```
