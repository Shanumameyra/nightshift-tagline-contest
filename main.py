#!/usr/bin/env python3
"""Nightshift Tagline Contest entry.

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included.

The program is fully deterministic: it writes the same fixed tagline on
every run, with no input, no randomness, no network access and no clock.
"""

import os

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and publishes its corrections."
)


def main() -> None:
    # Primary output path the grader mounts.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TAGLINE)
        return
    except OSError:
        # Fallback for a read-only /output mount in local runs:
        # same tagline, same bytes, written next to the program instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TAGLINE)


if __name__ == "__main__":
    main()
