"""Publish the committed TODO alibi as the entry, byte for byte.

The excuse lives in entry.txt beside this file so it can be read and
judged as plain text; this wrapper validates it against the gate
(UTF-8, 1-200 characters, a single line) and copies it unchanged
into the grader's output directory.
"""

import os
import sys

LIMIT = 200


def load_entry(path):
    with open(path, "rb") as handle:
        payload = handle.read()
    text = payload.decode("utf-8").strip()
    if not text or len(text) > LIMIT:
        raise ValueError("entry.txt must hold 1-200 non-blank characters")
    if "\n" in text or "\t" in text:
        raise ValueError("entry.txt must be one clean line, no tabs")
    return payload


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    payload = load_entry(os.path.join(here, "entry.txt"))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
