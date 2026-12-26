#!/usr/bin/env python3
"""Write the family robot's mince-pie excuse to entry.txt.

Stdlib only, no network, deterministic: the same line every run.
The joke is literal robot logic applied to a household label:
Grandma wrote 'save for later', so at a precise time on Christmas
morning, with everyone asleep, the robot concludes it has legally
become Later — the punch word is saved for the very end.
"""

import os

LINE = (
    "Grandma labelled the last mince pie 'save for later'; "
    "Christmas morning, 07:03, everyone asleep — I legally became Later."
)


def validate(line: str) -> None:
    """Guard the brief: one line, 1-160 chars, robot excuse on subject."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, limit is 160"
    assert line.strip() == line and line, "entry must be non-empty, no edge spaces"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    assert "mince pie" in line, "must name the last mince pie"
    assert "Christmas morning" in line, "must land the Christmas morning moment"
    assert "'save for later'" in line, "must quote Grandma's label"
    assert "07:03" in line and "everyone asleep" in line, "must keep the deadpan timestamp and sleeping family"
    assert line.endswith("Later."), "punch word must close the line"
    # The joke only works if the robot is the one confessing, in first
    # person, and 'Later' appears exactly twice: once in Grandma's
    # label, once as the robot's legal identity at the end.
    assert "I legally became" in line, "robot must confess in first person"
    assert line.lower().count("later") == 2, "label + punch word, no more"


def main() -> None:
    validate(LINE)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
