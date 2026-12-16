"""Write the bed's excuse to entry.txt.

Challenger mechanism: relationship guilt, not care-repair. The
bed treats the night as having slept together and accuses the
sleeper of sneaking out before breakfast; the headboard /
revolving-door punchline is the concrete bed-specific detail.
Revision after running the first draft: the excuse to stay is
now explicit ("Lie back down") before the punchline, so the
line refuses rising instead of only implying guilt, and the
length moves from 113 to 129 characters, deeper into the
90-160 byte joke band.
"""

import os

ENTRY = (
    "We slept together for 8 hours and you're sneaking out "
    "before breakfast? Lie back down — I have a headboard, "
    "not a revolving door."
)

MAX_CHARACTERS = 280


def check_entry(text):
    """Fail loudly if the excuse breaks the gate or drifts."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-280 gate"
    assert 90 <= len(text.encode("utf-8")) <= 160, (
        "joke board: stay in the 90-160 byte band"
    )
    assert "\n" not in text, "one line only"
    assert len(text) == 129, "winning line pinned at 129 chars"
    assert len(text.encode("utf-8")) == 131, "131 bytes with dash"
    for anchor in (
        "We slept together for 8 hours",
        "sneaking out before breakfast",
        "Lie back down",
        "headboard",
    ):
        assert anchor in text, f"missing anchor: {anchor}"
    lowered = text.lower()
    for saturated in (
        "blanket", "custody", "pillow", "monday", "hostage",
        "warm", "witness", "gravity", "union", "alarm",
        "mattress", "duvet", "snooze", "shoulder", "repair",
    ):
        assert saturated not in lowered, (
            f"saturated family word crept in: {saturated}"
        )
    assert text.endswith("not a revolving door."), (
        "must close on the revolving-door punchline"
    )


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
