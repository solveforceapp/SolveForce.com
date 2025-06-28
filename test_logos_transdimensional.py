from logos_transdimensional import LogosEngine


def test_run_synthesis():
    engine = LogosEngine()
    directive = "abc"
    result = engine.run_synthesis(directive)
    assert result["Input Directive"] == directive
    assert result["Universal Graphemic Hash"] == "010203"
    assert result["Harmonic Signature"]
    assert result["Transdimensional Frequency"].endswith("THz")
