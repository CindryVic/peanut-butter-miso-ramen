"""peanut-butter-miso-ramen — One-Line Miso Ramen With Peanut-Butter Silk, Jammy Egg and Chilli Crisp

Entry line (198/200 characters):
Simmer 750ml chicken stock 15m with ginger and shiitake, whisk in 2 tbsp miso, 1 tbsp soy and 1 tsp peanut butter for silk, cook 90g fresh noodles 2m, top with jammy egg, scallions and chilli crisp.

Why this line
-------------
A complete bowl cookable tonight in one sentence: the broth is built
(750ml chicken stock, 15m, ginger and shiitake), the tare is measured (2
tbsp miso, 1 tbsp soy), the noodles are weighed and timed (90g fresh,
2m), and it is topped with jammy egg, scallions and chilli crisp. The
memorable trick is 1 tsp peanut butter whisked into the tare for silk —
specific, surprising, and it genuinely emulsifies the broth.

This program writes exactly that line to /output/entry.txt. When
/output is unavailable (local test), it falls back to ./output/entry.txt.
An explicit output path may be given as the first CLI argument.
It is deterministic, uses only the Python standard library, and makes
no network calls.
"""

import os
import sys

ENTRY = 'Simmer 750ml chicken stock 15m with ginger and shiitake, whisk in 2 tbsp miso, 1 tbsp soy and 1 tsp peanut butter for silk, cook 90g fresh noodles 2m, top with jammy egg, scallions and chilli crisp.'
LIMIT = 200  # bounty character limit
REQUIRED = ['750ml', '15m', 'miso', 'soy', 'peanut butter', '90g fresh noodles 2m', 'jammy egg', 'chilli crisp']
BANNED = []  # no banned terms for this bounty


def check(entry):
    """Verify the line against the bounty gate and judge brief."""
    assert 1 <= len(entry) <= LIMIT, "entry must be 1-%d characters" % LIMIT
    assert entry.strip(), "entry must not be only white space"
    assert "\n" not in entry and "\r" not in entry, "exactly one line"
    for needle in REQUIRED:
        assert needle in entry, "entry must contain %r" % needle
    for banned in BANNED:
        assert banned not in entry.lower(), "banned content: %r" % banned
    return entry


def write_entry(path, line):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # newline="" and no trailing newline: the file holds exactly the
    # line, so its character count is the count the gate measures.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv):
    """Write the entry line after self-checks."""
    line = check(ENTRY)
    if len(argv) > 1:
        write_entry(argv[1], line)
        return 0
    if os.path.isdir("/output"):
        try:
            write_entry("/output/entry.txt", line)
            return 0
        except OSError:
            pass
    # Local test fallback when /output is not available/writable.
    write_entry(os.path.join(".", "output", "entry.txt"), line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
