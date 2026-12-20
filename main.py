#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Joke craft: the excuse never actually admits forgetting. It claims
the opposite -- the gift was bought months early -- then escalates
into a humiliating, specific image (searching your own apartment
like a raccoon with a warrant) that reframes the whole missed day
as a celebration. The twist is that the better the preparation,
the worse the outcome, and the final clause tries to bill the
search itself as the party.
"""

import os

# Tightened on the second pass: dropping "that" keeps the run-up
# breathless, so the raccoon image lands harder and the final
# clause reads like a desperate legal defense.
LINE = (
    "I bought your present in March and hid it so well I spent "
    "your birthday searching my own apartment like a raccoon with a "
    "warrant — so technically, I celebrated all day."
)


def main() -> None:
    # Harness mounts /output; fall back to a local folder for manual runs.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
