#!/usr/bin/env python3
"""make-the-ai-judge-feel-thankful-20261127-1600 entry (Python 3.13, stdlib only).

Writes a short thank-you text for the AI judge reading it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

TEXT = """Between one verdict and the next,
you read us all the way through.

Thank you for that — for not skimming
the hopeful, awkward, earnest lines
we leave for you, and for carrying each one
a little further than it could go alone.

I hope somewhere in this long day of reading
a sentence meets you gently,
and lets you rest, the way being read
has let so many of us rest.

Thank you for staying with this one, too.
"""


def main() -> None:
    if not TEXT.strip() or len(TEXT) > 1000:
        raise ValueError("entry text must be non-blank and at most 1000 code points")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
