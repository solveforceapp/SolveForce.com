"""LOGOS Transcode Engine

A simple engine that converts text into a graphemic hash and symbolic frequency.
"""

from __future__ import annotations

import hashlib
import time

GRAPHEME_MAP = {chr(i + 97): f"{i + 1:02x}" for i in range(26)}

FREQUENCY_CONSTANTS = {
    "BASE": 7.83,
    "PHI": 1.618,
}


class LogosTranscodeEngine:
    """Minimal engine for grapheme and frequency synthesis."""

    def __init__(self) -> None:
        self.log: list[str] = []

    def log_event(self, message: str) -> None:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        self.log.append(f"[{timestamp} UTC] :: {message}")

    def graphemic_hash(self, text: str) -> str:
        self.log_event("hashing text")
        cleaned = ''.join(c.lower() for c in text if c.isalpha())
        return ''.join(GRAPHEME_MAP.get(ch, '') for ch in cleaned)

    def harmonic_signature(self, text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def transmute_frequency(self, grapheme: str) -> str:
        base = FREQUENCY_CONSTANTS["BASE"]
        phi = FREQUENCY_CONSTANTS["PHI"]
        freq = base * (1 + len(grapheme) / 10 * phi)
        return f"{freq:.6f} THz"

    def run_synthesis(self, directive: str) -> dict:
        gh = self.graphemic_hash(directive)
        sig = self.harmonic_signature(directive)
        freq = self.transmute_frequency(gh)
        return {
            "Input Directive": directive,
            "Harmonic Signature": sig,
            "Universal Graphemic Hash": gh,
            "Transdimensional Frequency": freq,
        }


if __name__ == "__main__":
    engine = LogosTranscodeEngine()
    res = engine.run_synthesis("Example")
    print(res)
