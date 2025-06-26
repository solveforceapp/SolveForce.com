import sys
from html.parser import HTMLParser


class ValidationParser(HTMLParser):
    """Collect start and end tags to ensure proper nesting."""

    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"Mismatched closing tag: </{tag}>")
        elif self.stack:
            self.stack.pop()

    def close(self):
        super().close()
        while self.stack:
            self.errors.append(f"Unclosed tag: <{self.stack.pop()}>")


def validate_html(path: str) -> list[str]:
    """Return a list of structural errors in the HTML file."""
    parser = ValidationParser()
    with open(path, "r", encoding="utf-8") as f:
        parser.feed(f.read())
        parser.close()
    return parser.errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python html_validator.py <file.html>")
        return 1
    errors = validate_html(argv[1])
    if errors:
        print("Found issues:")
        for err in errors:
            print(f"- {err}")
        return 1
    print("HTML appears structurally sound.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
