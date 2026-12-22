#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Writes exactly one funny line: the annual appraisal a houseplant
would file on the person who has kept it alive, or failed to.
Deterministic, standard library only, no network access.
"""

import os


def review_line() -> str:
    """Return the houseplant's one-line performance review."""
    # Flat corporate appraisal vocabulary, turned into a verdict:
    # watering as a rare bonus, light sacrificed to interior design,
    # and visible decline rebranded as a positive trait.
    line = (
        "Needs improvement: waters me like it's an annual bonus, "
        "moved me to a dark corner for the aesthetic, then praised "
        "my yellowing leaves as 'showing resilience' in our one-to-one."
    )
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = review_line().strip()
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
