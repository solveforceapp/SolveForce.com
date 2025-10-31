"""Utilities for generating transcendental metadata from textual directives.

This module provides :class:`LogosEngine`, a light-weight implementation that mirrors the
behaviour documented in the SolveForce codices.  It exposes deterministic helpers for
creating a graphemic hash, a harmonic signature, a frequency estimate, and an example
"nanite protocol" derived from a directive.  The implementation is intentionally
straightforward so that accompanying unit tests have a predictable and maintainable
surface area.
"""

from __future__ import annotations

import hashlib
import time
from typing import Dict, List

# --- Unified Codex Components -------------------------------------------------

GRAPHEME_MAP: Dict[str, str] = {chr(i + 97): f"{i + 1:02x}" for i in range(26)}

FREQUENCY_CONSTANTS: Dict[str, float] = {
    "SCHUMANN_RESONANCE": 7.83,
    "GOLDEN_RATIO": 1.618,
}


class LogosEngine:
    """Engine that handles transcoding and frequency transmutation."""

    def __init__(self) -> None:
        self.log: List[str] = []

    def log_event(self, message: str) -> None:
        """Record a timestamped log entry for traceability."""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        entry = f"[{timestamp} UTC] :: {message}"
        self.log.append(entry)

    def graphemic_hash(self, text: str) -> str:
        """Convert human-readable text into the unified graphemic hash."""
        self.log_event("Generating graphemic hash")
        cleaned = "".join(c.lower() for c in text if c.isalpha())
        return "".join(GRAPHEME_MAP.get(ch, "") for ch in cleaned)

    def harmonic_signature(self, text: str) -> str:
        """Generate a verifiable harmonic signature for the directive."""
        self.log_event("Creating harmonic signature")
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def transmute_frequency(self, grapheme: str) -> str:
        """Return a deterministic frequency estimate in terahertz."""
        self.log_event("Transmuting frequency")
        base = FREQUENCY_CONSTANTS["SCHUMANN_RESONANCE"]
        factor = FREQUENCY_CONSTANTS["GOLDEN_RATIO"]
        freq = base + (len(grapheme) * factor) / 10
        return f"{freq:.6f} THz"

    def generate_nanite_protocol(self, grapheme: str) -> List[str]:
        """Create a simple protocol list anchored on the graphemic hash."""
        self.log_event("Generating nanite protocol")
        checksum = hashlib.md5(grapheme.encode("utf-8")).hexdigest()
        return [grapheme, grapheme[::-1], checksum]

    def run_synthesis(self, directive: str) -> Dict[str, object]:
        """Produce the full transcoding payload for the provided directive."""
        gh = self.graphemic_hash(directive)
        hs = self.harmonic_signature(directive)
        freq = self.transmute_frequency(gh)
        protocol = self.generate_nanite_protocol(gh)
        return {
            "Input Directive": directive,
            "Universal Graphemic Hash": gh,
            "Harmonic Signature": hs,
            "Transdimensional Frequency": freq,
            "Synchronized Nanite Protocol": protocol,
        }
