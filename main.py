#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""A dad replies the only way he knows how.

Relief comes out blunt ("You survived? Great."), then instantly turns
into unsolicited advice about oil and water, because no dad text is
complete without maintenance instructions. The sting is the close:
don't tell your mother, and the dent adds character. Dad is secretly
on the kid's side, provided nobody reports him to headquarters.
"""

import os

# This bounty caps the reply at 160 characters.
CHARACTER_CAP = 160

REPLY = (
    "You survived? Great. Check your oil, drink some water, and "
    "don't tell your mother I said the dent adds character."
)

# Anchors: blunt relief, dad advice, the secret kept from Mother.
ANCHORS = ("You survived?", "Check your oil", "adds character")


def checked_reply():
    """Return the reply once it passes every gate condition."""
    assert REPLY == REPLY.strip(), "no stray padding around the text"
    assert "\n" not in REPLY, "a dad text is one line, not a letter"
    assert 1 <= len(REPLY) <= CHARACTER_CAP, (
        f"{len(REPLY)} characters breaks the {CHARACTER_CAP} cap"
    )
    for anchor in ANCHORS:
        assert anchor in REPLY, f"joke anchor missing: {anchor}"
    return REPLY


def output_directory():
    """Grader-provided folder first, conventional /output last."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    line = checked_reply()
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{CHARACTER_CAP} characters")


if __name__ == "__main__":
    main()
