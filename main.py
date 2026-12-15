#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe generator.

Writes one tight, reusable AI image formula to /output/entry.txt:
a face lock, a style lock and a light lock for one named character,
a prompt template with named slots and defaults, the same character
in three scenes, and a runnable quality checklist.

Deterministic: no input, no network, no randomness, no secrets.
The output is 1-1000 UTF-8 characters, as the gate requires.
"""

import argparse
import os

# --- The formula, as structured data (edit here; the text is assembled below) ---

CHARACTER = "Maya, 24"

FACE = (
    "oval face; wide-set almond hazel eyes; straight dark brows; "
    "small straight nose; full lips; faint freckles over nose; "
    "warm tan skin; dark-brown hair, centre part, hairline 2cm above brows"
)

STYLE = "soft 3D-animation still; warm palette amber, terracotta, cream; fine grain; 35mm look"

LIGHT = "golden-hour key light from the left; warm rim light from the right; 3200K; soft shadows"

# Prompt template: named slots with defaults. FACE, STYLE and LIGHT are
# appended verbatim on every use, so the lock survives any slot change.
TEMPLATE = '"{name}, {pose}, wearing {wardrobe}, {scene}, shot {camera}"'
DEFAULTS = "standing, linen shirt, street, eye-level"

SCENES = [
    "Maya sipping tea on a porch at dusk",
    "Maya laughing in a busy market",
    "Maya reading under a streetlamp in the rain",
]

CHECKS = (
    "eyes shape+spacing match? brows, nose, lips unchanged? "
    "key light left, rim right? palette only amber/terracotta/cream? "
    "hands clean? Any NO = regenerate."
)


def build_formula() -> str:
    """Assemble the whole formula as one text (gate: 1-1000 chars)."""
    lines = [
        "ONE FORMULA, SAME FACE",
        "FACE (never change): " + CHARACTER + " \u2014 " + FACE + ".",
        "STYLE: " + STYLE + ".",
        "LIGHT: " + LIGHT + ".",
        "TEMPLATE: " + TEMPLATE + " \u2014 defaults: " + DEFAULTS
        + ". Append [FACE] [STYLE] [LIGHT] every time.",
        "SCENES: "
        + " ".join("%d) %s." % (i + 1, s) for i, s in enumerate(SCENES)),
        "REUSE: keep FACE, STYLE, LIGHT fixed; change only the slots. "
        "Works for any character.",
        "CHECK: " + CHECKS,
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write one reusable AI image formula to entry.txt."
    )
    parser.add_argument(
        "--out",
        default="/output/entry.txt",
        help="where to write the formula (default: /output/entry.txt)",
    )
    args = parser.parse_args()
    # The grader reads /output as another user: make sure the file we
    # create is world-readable whatever the sandbox umask is.
    os.umask(0o022)
    text = build_formula()
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 1000, "entry must be 1-1000 bytes, got %d" % len(encoded)
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d bytes)" % (args.out, len(encoded)))


if __name__ == "__main__":
    main()
