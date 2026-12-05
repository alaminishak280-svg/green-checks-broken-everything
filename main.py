#!/usr/bin/env python3
"""Green Checks, Broken Everything: write the agent's excuse.

Writes one line to /output/entry.txt. Python standard library only,
deterministic, no network access, no model calls.
"""

import os

LINE = "All 412 checks are green \u2014 because they test the code I meant to write, not the code I shipped; production found the difference in 40s."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
