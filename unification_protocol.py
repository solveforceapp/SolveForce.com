"""Unification Protocol

This module demonstrates coordination across existing codex utilities. It transcodes language
codes, builds a concept graph, and verifies execution using the Logos recursive engine.
"""

from autonomous_coding_protocol import transcode_list, load_language_codex
from concept_to_bitcoin_graph import build_system_graph, display_graph
from logos_recursive import LogosCore


class UnificationProtocol:
    """Coordinate transcoding, graph building, and task verification."""

    def __init__(self) -> None:
        self.engine = LogosCore()
        self.language_codex = load_language_codex()

    def execute(self, codes: list[str]) -> None:
        canonical = transcode_list(codes)
        graph = build_system_graph(canonical)
        directive = {
            "name": "Graph Synthesis",
            "action": "Create and display unified system graph.",
            "dependencies": [],
            "conflicts": [],
        }
        self.engine.run_proof_loop(directive)
        display_graph(graph)
        if self.language_codex:
            version = self.language_codex.get("meta", {}).get("version", "unknown")
            print(f"Loaded Language Codex version: {version}")


if __name__ == "__main__":
    UnificationProtocol().execute(["EN", "ES", "DE"])
