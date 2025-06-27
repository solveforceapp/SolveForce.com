"""Autonomous Coding Protocol.

This module provides simple utilities for transcoding language strings to a
canonical form. It can be extended to incorporate additional scripts or
language corrections so that communication remains coherent across systems.

The word "autonomous" comes from the Greek *autonomos* (self-law),
emphasizing self-governance and consistent operation.
"""

from pathlib import Path
import json

LANGUAGE_MAPPING = {
    "EN": "English",
    "ES": "Spanish",
    "FR": "French",
    "DE": "German",
    "RU": "Russian",
    "JP": "Japanese",
    "CN": "Chinese",
}


def load_language_codex(path: str = "language_codecs.json") -> dict:
    """Return the language codec metadata if available."""
    file_path = Path(path)
    if not file_path.is_file():
        return {}
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def transcode_language(code):
    """Return the mapped language for a given short code."""
    return LANGUAGE_MAPPING.get(code.upper(), code)


def transcode_list(codes):
    """Transcode a list of language codes into canonical names."""
    return [transcode_language(c) for c in codes]


if __name__ == "__main__":
    sample = ["EN", "ES", "RU", "JP"]
    print(transcode_list(sample))
