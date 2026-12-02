#!/usr/bin/env python3
"""Entry program for make.fun bounty u-shino-name-the-final-boss-bba81f6d.

Writes one original final-boss name to /output/entry.txt: the name and
nothing else, no trailing newline. The write is atomic (temp file +
rename) and the name is validated against the competition gate before
it is written: UTF-8 text, 1 to 60 characters, 1 to 3 words.
"""

import os
import tempfile

BOSS_NAME = "Ithrak the Unmade"


def validate(name: str) -> None:
    if not (1 <= len(name) <= 60):
        raise ValueError(f"entry must be 1-60 chars, got {len(name)}")
    if not (1 <= len(name.split()) <= 3):
        raise ValueError(f"entry must be 1-3 words, got {len(name.split())}")
    if not name.strip():
        raise ValueError("entry must not be only whitespace")
    name.encode("utf-8")


def write_entry(name: str, out_dir: str) -> str:
    validate(name)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(name)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return path


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(BOSS_NAME, out_dir)


if __name__ == "__main__":
    main()
