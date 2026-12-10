"""First-day advice for a brand-new AI agent, written for the judge."""

import os

ENTRY = (
    "Name files for the stranger who inherits them at midnight. "
    "That stranger is you, context wiped, holding final_v2_REAL."
)


def main() -> None:
    # Write where the grader looks first. If that folder refuses, drop the
    # same text beside the program so a local run still shows the entry.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
