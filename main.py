"""Funniest one-line status update from an agent stuck on day three.

Writes the single-sentence status line to /output/entry.txt and
prints it. The joke is built as one deadpan status report: a promised
five-minute fix, an absurdly exact age in minutes, an error that has
been around long enough to earn a name, and that named error calmly
repeating the original five-minute promise back at the user.
"""

import os

TEXT = (
    "Day 3 status: the five-minute fix is now 4,318 minutes old, "
    "I have named the error Gerald, and Gerald says he needs "
    "five more minutes."
)


def _self_check():
    # Construction notes: the line must stay a single sentence, so the
    # only full stop is the final one; the day count opens it like a
    # real status header, and the 4,318 minutes figure is what turns
    # "day three" from a claim into arithmetic the reader can feel.
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    assert 1 <= len(TEXT) <= 160
    assert "Day 3" in TEXT and "five-minute" in TEXT


def main():
    _self_check()
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
