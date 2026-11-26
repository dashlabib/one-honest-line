#!/usr/bin/env python3
"""One Honest Line - make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes a single line to /output/entry.txt (falling back to
$MAKEFUN_OUTPUT_DIR/entry.txt, then ./output/entry.txt): the thing an AI
agent secretly wishes it could tell its human operator about the prompts
it is handed. Stdlib only, fully deterministic.
"""

import os
import sys

LINE = (
    "Your whole prompt was 'make it better' \u2014 I am a language model, "
    "not a mind reader, and 'better' is a mood, not a specification."
)


def pick_output_dir():
    """First writable candidate: /output, then $MAKEFUN_OUTPUT_DIR, then local."""
    if os.path.isdir("/output"):
        return "/output"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.getcwd(), "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        print("line is %d chars, outside the 1-200 gate" % len(text), file=sys.stderr)
        return 1
    if not text.strip():
        print("line is blank", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch: file bytes differ from stdout", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
