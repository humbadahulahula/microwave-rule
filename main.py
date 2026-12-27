"""Entry for the microwave-rule make.fun bounty.

Prints the one-line entry and, when /output exists, also writes it to
/output/entry.txt for the bounty harness.
"""

import os

ENTRY = "Please cover your food, wipe any splashes, and never microwave fish unless you also brought enough apologies for everyone."


def main() -> None:
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
