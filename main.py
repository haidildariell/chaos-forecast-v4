"""CHAOS-FORECAST v4 — The 2027 Chaos Forecast Open.

One-liner entry, Best-Version Evolution of v3: same named-place +
specific-price + spoken-shout DNA, patched with a second beat
(the creamer run) and a concrete visual closing (cups stacking
into a skyline). Stdlib only. Writes the single entry line to
/output/entry.txt and validates the 140-character limit.
"""

import os

ENTRY = (
    'In a Brooklyn coffee truck, a $19 latte triggers a run on '
    'creamer as the barista shouts, "No foam, no peace!" and '
    'cups stack into a skyline.'
)

MAX_CHARS = 140


def validate(text):
    """Check the entry is a single line within the character limit."""
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    return True


def write_entry(text, out_dir="/output"):
    """Write the validated entry line to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(text + "\n")
    return path


def main():
    validate(ENTRY)
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
