import argparse
import json
from pathlib import Path

from . import select


def main():
    parser = argparse.ArgumentParser(description="Select reviewed AI disagreements for regression testing")
    parser.add_argument("reviews", type=Path, help="JSONL with id, prompt, a, b, choice, optional category")
    parser.add_argument("--budget", type=int, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.reviews.read_text(encoding="utf-8").splitlines() if line.strip()]
    report = json.dumps(select(rows, args.budget), indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
