# SOLVEFORCE.COM

See [SolveForce Convergence Codex](SolveForce_Convergence_Codex.md) for more details.

## Scripts

A small helper script generates an OpenAPI specification for harmonic signal orchestration:

```bash
python3 generate_harmonic_orchestration_api.py
```

The resulting JSON file is written to `/mnt/data/harmonic_orchestration_api.json`.

### Building

An example `build.xml` is provided for environments that expect an Ant build file. It simply echoes a message and does not perform compilation.

### Testing

YAML-based tests require the `PyYAML` package. If it is not installed, the YAML tests will be skipped automatically.
