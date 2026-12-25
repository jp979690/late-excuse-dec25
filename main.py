#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work

Late excuse: the train held a team-building exercise at every station.
"""
import os

TEXT = 'I left on time; my train, however, held a team-building exercise at every station and promoted the slowest passenger to driver.'
assert len(TEXT) + 1 <= 140


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
