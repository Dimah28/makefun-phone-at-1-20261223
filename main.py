#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

Writes one funny line to entry.txt inside MAKEFUN_OUTPUT_DIR
(the harness sets it to /output). Python standard library only,
deterministic: identical bytes every run.

Judge brief, in order: a funny excuse for a phone dying at 1%,
in the phone's own voice; the biggest laugh from a fresh idea;
a desperate phone bargaining, blaming or going dramatic; tight,
punch at the end; natural English. So the dying phone gives its
last words like a farewell speech -- gracious to the charger,
then blaming the one culprit nobody suspects: the flashlight
left burning in a pocket for six hours. 115 characters, inside
the 1-140 gate.
"""

import os

ENTRY = (
    "Tell my charger it wasn't personal. Tell the flashlight you "
    "left on in your pocket for six hours it absolutely was."
)


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-140")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be one non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
