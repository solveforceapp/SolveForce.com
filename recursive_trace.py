import os
import argparse


def trace_to_root(start_path):
    """Return a list from the starting path up to the filesystem root."""
    path = os.path.abspath(start_path)
    trace = [path]
    while True:
        parent = os.path.dirname(path)
        if parent == path:
            break
        trace.append(parent)
        path = parent
    return trace


def main():
    parser = argparse.ArgumentParser(description="Trace path to root and back recursively")
    parser.add_argument("start", nargs="?", default=".", help="Starting directory")
    args = parser.parse_args()

    steps = trace_to_root(args.start)
    print("Tracing to root:")
    for step in steps:
        print(f" - {step}")

    print("Returning to start:")
    for step in reversed(steps[:-1]):
        print(f" - {step}")


if __name__ == "__main__":
    main()
