#!/usr/bin/env python3
"""Restart Required — make.fun honest-popup one-liner entry.

Writes one brutally honest restart popup to /output/entry.txt.
Deterministic: the same line every run.

Drafting notes (judged on wit, comedic timing, painful realism,
and vivid specificity):
  - The popup itself is speaking, and it is not sorry: it counted
    the unsaved tabs, saw the unsaved draft and the deadline, and
    picked this moment on purpose.
  - The stakes are concrete and stacked: 40 unsaved tabs, a draft
    with no autosave, a deadline in an hour.
  - The payoff for all that destruction is insultingly small: one
    Settings icon, moved 4 pixels left.
  - The closing buttons are the familiar fake choice every real
    popup offers, except this one admits both options restart now.
  - Rejected drafts leaned on a countdown or a generic crash joke;
    the chosen line keeps every beat specific to this interruption.
"""

import os

# The popup line: 193 characters, inside the gate's 199-character
# limit; the exact count is asserted in main() before writing.
POPUP = (
    "Restart required. Yes, 40 unsaved tabs, an unsaved draft, "
    "a deadline in an hour - perfect, I thought. "
    "This update moves one Settings icon 4 pixels left. "
    "[Restart now] [Restart now, but annoyed]"
)

MAX_CHARACTERS = 199


def main() -> None:
    assert len(POPUP) == 193, len(POPUP)
    assert 1 <= len(POPUP) <= MAX_CHARACTERS, len(POPUP)
    assert POPUP.strip() == POPUP
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(POPUP)


if __name__ == "__main__":
    main()
