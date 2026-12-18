"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Rebuild after round 1: the first entry checked into lost property under
a fake name and landed mid-field, because the punch was melodrama, not
a laugh. This line keeps the concrete umbrella detail that worked --
eight ribs, three of them bent in the owner's bus door -- and swaps the
ending for a counted betrayal: replaced by Friday with a six-pound
station umbrella. The last four words are the petty curse on the
replacement, which is where the laugh lives.

The program writes exactly one funny line, in the umbrella's own
voice, to /output/entry.txt. The line is 120 characters, well under
the 280-character cap, one line, UTF-8, no links and no list.
"""

import os

# The excuse itself. Eight ribs is the umbrella's body count of itself;
# three bent in the bus door is the grievance with a place and a cause;
# "by Friday" and the six-pound price make the replacement a dated,
# priced betrayal instead of a vague sadness; "I hope she bends" turns
# the vanishing into a jilted lover's curse, which is the twist.
LINE = (
    "Eight ribs, three bent in your bus door, and you replaced me "
    "by Friday with a \u00a36 one from the station. I hope she bends."
)

MAX_CHARACTERS = 280
OUTPUT_PATH = "/output/entry.txt"


def check_line(text):
    """Enforce the entry gate before anything is written.

    The gate is UTF-8 text of 1 to 280 characters, not only space,
    a single line. Failing here is better than writing an entry the
    grader would reject.
    """
    assert 1 <= len(text) <= MAX_CHARACTERS, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one line"
    text.encode("utf-8")  # raises if the line is not encodable
    return text


def main():
    line = check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
