"""Cold brew concentrate entry.

Choices: a 1:5 coffee-to-water concentrate (50g coffee, 250g water) is
strong enough to dilute 1:1 over ice without tasting washed out, yet
not so concentrated that extraction turns harsh. Coarse grounds and a
16-hour covered steep give sweet, repeatable extraction with low acid.
Paper straining keeps fines out of the cup, and the pro secret -- never
squeezing the grounds -- avoids forcing bitter, astringent liquid from
the spent coffee bed into the finished concentrate.
"""

import os
import sys

ENTRY = (
    "50g coarse coffee + 250g filtered water (1:5), steep 16h covered "
    "at room temp, paper-strain; dilute 1:1 over ice. Secret: never "
    "squeeze grounds, or bitterness follows."
)


def self_check(text):
    """Verify the entry meets the format limits before writing it."""
    assert len(text) <= 180, f"entry too long: {len(text)} chars"
    assert text.isascii(), "entry must be plain ASCII"
    assert "\n" not in text, "entry must be one line"
    for token in ("50g", "250g", "coarse", "16h", "1:1"):
        assert token in text, f"missing required detail: {token}"


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="ascii") as fh:
            fh.write(ENTRY + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError as exc:
        print(f"warning: could not write /output/entry.txt: {exc}",
              file=sys.stderr)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
