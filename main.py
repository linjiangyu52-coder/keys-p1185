#!/usr/bin/env python3
"""The Luggage Key Finally Got a Vote.

Entry for make.fun's "Your Keys Locked Themselves Inside -
One-Sentence Excuse": writes the keys' one-sentence excuse
to /output/entry.txt.
"""

import os

EXCUSE = (
    "We stayed inside on purpose: the front-door key is tired of "
    "slitting delivery boxes, the mailbox key refuses more thumbnail "
    "duty, and the tiny luggage key, unconsulted since 2019, finally "
    "got a vote."
)

# The brief in checks: the keys speak for themselves ("We ..."),
# everyday grievances are named, and it all lands in one sentence.
REQUIRED = ("We stayed inside", "front-door key", "delivery boxes",
            "mailbox key", "thumbnail", "luggage key", "2019", "vote")


def check(text):
    assert "\n" not in text, "excuse must be one line"
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1..200"
    assert text.endswith("."), "excuse must end with a full stop"
    assert text.count(".") == 1, "excuse must be exactly one sentence"
    assert "!" not in text and "?" not in text, "one sentence only"
    for marker in REQUIRED:
        assert marker in text, f"missing everyday detail: {marker}"


def main():
    check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(path, 0o644)
    print(f"wrote {len(EXCUSE)} characters "
          f"({len(EXCUSE.split())} words) to {path}; all checks passed")
    print(EXCUSE)


if __name__ == "__main__":
    main()
