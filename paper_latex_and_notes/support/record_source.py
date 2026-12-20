"""Inventory a local reference PDF without copying its contents into the project."""
import argparse
import hashlib
import json
from pathlib import Path
from pypdf import PdfReader


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", choices=["sutton-barto", "sutton-barto-2020", "hamid-rl",
                                        "hamid-deep-66", "hamid-deep"])
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--url", required=True, help="Verified public source URL")
    parser.add_argument("--retrieved", required=True, help="Actual retrieval date in ISO format")
    args = parser.parse_args()
    data = args.pdf.read_bytes()
    info = {"key": args.key, "retrieved": args.retrieved, "url": args.url,
            "sha256": hashlib.sha256(data).hexdigest(), "pages": len(PdfReader(args.pdf).pages)}
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
