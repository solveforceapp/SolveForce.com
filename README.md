# SOLVEFORCE.COM

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

## Utilities

This repository contains a base64 encoded representation of the Roman codex
(`roman_codex_base64.txt`). Run the following script to decode the file and
update `roman_codex_table.md`:

```bash
npm run decode-codex
```

The script `decode_roman_codex.js` will decode the base64 data and write the
resulting table to `roman_codex_table.md`.
