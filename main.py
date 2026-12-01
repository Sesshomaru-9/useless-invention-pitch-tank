#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun bounty
u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.

Writes one single-line pitch (<= 200 chars) selling a completely useless
everyday invention to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic,
Python 3 standard library only, no network, no randomness.

Safety rules:
- Never writes into the repository directory: if the resolved output
  directory is the repo dir or inside it, refuse and exit 0.
- If MAKEFUN_OUTPUT_DIR is unset or empty, fall back to a fresh
  temporary directory outside the repo.
- Never raises: any failure exits 0 without writing anything.
"""

import os
import sys
import tempfile

ENTRY = ("Investors, meet the Dehydrator 3000: it removes the water from "
         "your water, leaving pure, crunchy hydration you can finally chew.")
# Pitch idea: a named made-up object (the Dehydrator 3000) whose ordinary
# job is hydration, which it does worse than nothing — it takes the water
# out of water. The sales logic holds just long enough to become
# ridiculous, and the line closes on its strongest beat: crunchy hydration
# you can finally chew. Spoken straight to the investor, straight face
# throughout, no pun stretched to fill the line.

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def _is_in_repo(path):
    """True if path resolves to the repo dir or anywhere inside it."""
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(REPO_DIR)
    return resolved == repo or resolved.startswith(repo + os.sep)


def _validate_entry(entry):
    """Guard the competition gate: 1-200 chars, one line, valid UTF-8."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(entry))
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")


def main():
    try:
        _validate_entry(ENTRY)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    try:
        if not ENTRY.strip():
            return 0
        if "\n" in ENTRY or "\r" in ENTRY:
            return 0
        ENTRY.encode("utf-8")

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
        if not out_dir:
            out_dir = tempfile.mkdtemp(prefix="useless-invention-pitch-tank-")
        if _is_in_repo(out_dir):
            return 0

        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _is_in_repo(target):
            return 0
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        with open(target, "r", encoding="utf-8") as handle:
            back = handle.read()
        if back != ENTRY:
            try:
                os.remove(target)
            except Exception:
                pass
            return 0
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
