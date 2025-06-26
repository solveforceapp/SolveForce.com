import subprocess
import sys
from logos_transcode_engine import LogosEngine


def test_run_synthesis_basic():
    engine = LogosEngine()
    directive = "abc"
    result = engine.run_synthesis(directive)
    expected_hash = engine.graphemic_hash(directive)
    assert result["Input Directive"] == directive
    assert result["Universal Graphemic Hash"] == expected_hash
    assert result["Harmonic Signature"].isalnum()
    assert result["Transdimensional Frequency"].endswith("THz")
    assert result["Synchronized Nanite Protocol"][0] == expected_hash


def test_cli_output(tmp_path):
    cmd = [sys.executable, "logos_transcode_engine.py", "xyz"]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert "LOGOS :: FINAL SYNTHESIZED OUTPUT" in result.stdout
