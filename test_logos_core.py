import pytest
from logos_recursive import LogosCore


def test_valid_reference():
    engine = LogosCore()
    directive = {
        "name": "Cross Reference",
        "action": "Check valid reference",
        "dependencies": [],
        "conflicts": [],
        "references": ["ethos_of_connection"],
    }
    engine.run_proof_loop(directive)
    assert any("Execution complete" in e for e in engine.log)


def test_alias_reference():
    engine = LogosCore()
    alias = "SolveForce Convergence Codex: Ethos of Connection"
    directive = {
        "name": "Alias Reference",
        "action": "Alias mapping",
        "dependencies": [],
        "conflicts": [],
        "references": [alias],
    }
    engine.run_proof_loop(directive)
    assert any("REFERENCES: ethos_of_connection" in e for e in engine.log)

