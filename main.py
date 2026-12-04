#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins - make.fun entry.

Writes a one-sentence Solana price call for tomorrow (Saturday 5 Dec 2026)
to /output/entry.txt. The call is a fixed text baked into this program: it
reads nothing from the network, the git history, or any file it does not
ship, so every run writes the exact same bytes.
"""

import os

CALL = (
    "SOL closes Saturday at $64.50, right on the $64.45 seven-day low: "
    "the bounce off the $62.35 flush stalled at $70.90 on $9.4B of "
    "volume and faded again at $69.90 today, with sellers pressing "
    "$66.59; invalid above $69.90."
)

# v4 attempted: adding "down 29% in a month" scored 11/12 (clarity dropped) -
# no gain over v3's 12/12, so v3 stays the submitted version (convergence).

# Levels behind the call (all live, 4 Dec 2026 ~11:50 UTC): flush low $62.35,
# bounce peak $70.90, today's high $69.90, today's low $66.59, 24h volume $9.4B,
# seven-day low $64.45, seven-day range $64.45-$73.65, 30-day return -29%.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
