"""Phone at 1%: The Funniest Excuse — make.fun one-liner entry.

Selection: 16 candidates across four angles (emotional motive, specific
moment/number, concrete prop, identity reversal) were scored on the
90-140 byte band, a number, a concrete prop, an end-loaded punch, and
freshness. The flashlight/charger scene won; it was then compressed
from 115 to 103 bytes with no detail lost. Full scoring in dev/notes.txt.
Improver pass: five variants re-checked against the same criteria; the
103-byte original kept — every variant was longer or explained the joke.
"""

import os

ENTRY = (
    "I'm at 1% after 20 minutes as your flashlight while you hunted "
    "for the charger already plugged into me."
)


def main() -> None:
    # Prefer the grader's /output; fall back to ./entry.txt locally.
    for out_dir in ("/output", "."):
        try:
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the current directory")


if __name__ == "__main__":
    main()
