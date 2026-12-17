"""Cold brew concentrate entry.

Choices: a 1:5 coffee-to-water concentrate (100g coffee to 500g water)
is strong enough to store yet dilutes cleanly about 1:1 for drinking.
Coarse grounds and a long, cold fridge steep favour sweetness over the
harsh compounds hot or fine-ground brewing pulls out, and paper
straining keeps the cup clean. The pro secret targets the most common
home mistake: squeezing the spent grounds forces out bitter liquid
that undoes the gentle extraction, so the recipe says never to do it.
Exact gram weights and times make the result repeatable batch to batch.
"""

import os
import sys

ENTRY = (
    "100g coarse-ground coffee + 500g filtered water (1:5); "
    "steep 16h in fridge, paper-strain, dilute 1:1 with water/milk. "
    "Secret: never squeeze grounds - that releases bitterness."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(line: str) -> None:
    """Verify the entry fits the format and carries every required cue."""
    assert line.isascii(), "entry must be plain ASCII"
    assert "\n" not in line and line == line.strip(), "entry must be one line"
    assert len(line) <= 180, f"entry is {len(line)} chars, limit is 180"
    for token in ("100g", "500g", "coarse-ground", "16h", "1:5", "1:1"):
        assert token in line, f"entry is missing {token!r}"


def main() -> int:
    self_check(ENTRY)
    try:
        with open(OUTPUT_PATH, "w", encoding="ascii") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        print(f"warning: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
