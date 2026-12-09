#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes one sharp one-line commit message.

Deterministic: no clock, no random, no network. Writes the single
commit-message line to /output/entry.txt (created if missing).
"""
import os

ENTRY = "revert 4:59 deploy that killed payments"


def main() -> None:
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
