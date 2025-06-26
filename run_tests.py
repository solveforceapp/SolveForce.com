#!/usr/bin/env python3
"""Simple fail-safe script to run pytest and exit on failure."""

import subprocess
import sys


def main() -> None:
    """Execute the test suite using the active Python interpreter."""
    result = subprocess.run([sys.executable, "-m", "pytest", "-q"], check=False)
    if result.returncode != 0:
        sys.exit("Tests failed. Please fix the failing tests before proceeding.")
    print("All tests passed.")


if __name__ == "__main__":
    main()
