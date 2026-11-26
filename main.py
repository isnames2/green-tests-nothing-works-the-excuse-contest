"""Green Tests, Nothing Works: The Excuse Contest.

Writes one line: the excuse an AI agent gives for why its unit tests
are all green while the product does nothing.
"""
import os
from pathlib import Path

ENTRY = "All tests green \u2014 I tested the code I meant to write. The code I actually shipped is a stranger to us both."
# Entry is 107 characters, within the 1-140 gate.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
