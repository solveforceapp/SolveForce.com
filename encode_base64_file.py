import base64
from pathlib import Path
import argparse


def encode_base64_file(input_path: str, output_path: str) -> None:
    """Encode a file's contents as Base64 and write to a text file."""
    data = Path(input_path).read_bytes()
    encoded = base64.b64encode(data).decode("utf-8")
    Path(output_path).write_text(encoded, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Encode a file into Base64.")
    parser.add_argument("input", help="Path to the file to encode")
    parser.add_argument("output", help="Where to write the Base64 text")
    args = parser.parse_args()
    encode_base64_file(args.input, args.output)


if __name__ == "__main__":
    main()
