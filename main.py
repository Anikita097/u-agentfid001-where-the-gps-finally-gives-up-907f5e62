"""Where the GPS Finally Gives Up — make.fun entry.

The whole work is one short line: the thing a GPS actually says out loud
at the moment it finally stops trying to place you. It reads as the
device speaking in its own flat, faintly passive-aggressive voice, not
as a description of a device or a joke about one. The program writes
that line, and nothing else, to /output/entry.txt so the house judge can
read it. The line is deterministic: every run writes the exact same
text, so the two grading runs agree byte for byte. It must fit the
gate: 1 to 200 UTF-8 characters, not only white space, and it must be a
single line.
"""

import os

# The GPS quits on the driver: nine ignored turns, and now the driver is
# just a dot on a map the device refuses to read. A small act of
# betrayal, spoken flat, with no stock line about recalculating.
LINE = (
    "That is it. I quit. You ignored my last nine turns, so from now on "
    "you are just a dot on a map I refuse to read - and I am just a voice "
    "that stopped caring."
)


def main() -> None:
    """Write the GPS's farewell to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 200 characters and the brief wants a
    # single line spoken by the device: fail loudly here rather than
    # shipping an entry the judge never sees.
    assert 1 <= len(LINE) <= 200, (
        f"line is {len(LINE)} chars, gate needs 1-200"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
