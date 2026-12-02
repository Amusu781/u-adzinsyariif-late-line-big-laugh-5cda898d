#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry generator.

Writes one short, straight-faced excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUT/entry.txt).

The line follows the one-liner playbook: one mechanism, one twist,
punch last. Three beats — setup (the boring admin errand, already done
inside the work system), violation (the paperwork goes to the wrong
hands), cover-up/artefact (the wrong recipient's verdict, delivered in
public). No wink, no explanation, ends on the punch.
"""

import os

OUT = os.environ.get("MAKEFUN_OUT", "/output")

ENTRY = (
    "I filed my late notice with reception at 8:15 \u2014 they stamped it "
    "and handed it to the temp, who read it out at the morning briefing."
)


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never OUT itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    # Verify the file on disk against the sealed scorer's gate:
    # UTF-8 text, 1-140 characters, not only white space.
    with open(os.path.join(OUT, "entry.txt"), encoding="utf-8") as fh:
        written = fh.read()
    assert written.strip(), "entry.txt must not be only white space"
    assert 1 <= len(written) <= 140, (
        f"entry.txt must be 1-140 chars, got {len(written)}"
    )
    assert written.strip() == text, "entry.txt content mismatch"


if __name__ == "__main__":
    main()
