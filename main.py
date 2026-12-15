#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text an alarm clock sends its owner at
5 A.M. The joke is a relationship talk, not a snooze-button gag:
cheerful greeting, then the wounded observation that the owner only
ever touches the clock in anger, landing on the final word.
Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft that explained itself ("...angry at me
# for doing the job you asked me to do last night"); the explanation
# is cut so the line lands on "angry" and reads like one text.
LINE = (
    "Morning! It's 5 A.M., and we need to talk about how you "
    "only ever touch me when you're angry."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, ends with a period.
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".") and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
