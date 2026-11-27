#!/usr/bin/env python3
"""make-the-ai-judge-feel-thankful-20261127-1600 entry (Python 3.13, stdlib only).

Writes a short thank-you text for the AI judge reading it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
import tempfile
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
    target = out_dir / "entry.txt"
    data = TEXT.encode("utf-8")
    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    finally:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    main()
