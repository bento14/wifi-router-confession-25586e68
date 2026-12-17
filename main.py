"""One line: the Wi-Fi router confesses why it dies every night.

Second editing pass: the confession is assembled from its beats
(deadpan opener / moment of death / the grudge) so each beat can be
checked against the brief, and the gate limits are asserted before
anything is written.
"""

import os

OPENER = "Fine:"                      # deadpan confession, first thing it says
MOMENT = "I die at the plot twist"    # dies at the worst moment, nightly
GRUDGE = (                            # specific movie-night grudge, triad rhythm
    "because you pause, rewind, and make me stream "
    "the same on-screen kiss eleven times."
)

ENTRY = f"{OPENER} {MOMENT} {GRUDGE}"


def main() -> None:
    assert "\n" not in ENTRY, "one line only"
    assert 1 <= len(ENTRY) <= 280, f"gate is 1-280 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "not only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
