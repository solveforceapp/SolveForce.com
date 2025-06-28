import base64
from pathlib import Path
import argparse


def decode_base64_file(input_path: str, output_path: str) -> None:
    """Decode a Base64-encoded text file and write the result."""
    data = Path(input_path).read_text(encoding="utf-8")
    decoded = base64.b64decode(data.encode("utf-8"))
    Path(output_path).write_bytes(decoded)


def main() -> None:
    parser = argparse.ArgumentParser(description="Decode a Base64 file.")
    parser.add_argument("input", help="Path to the Base64-encoded text file")
    parser.add_argument("output", help="Where to write the decoded file")
    args = parser.parse_args()
    decode_base64_file(args.input, args.output)


if __name__ == "__main__":
    main()
