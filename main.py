"""The Useless Invention Pitch Tank entry.

Writes a single one-line pitch (1-200 characters) to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).

The pitch sells a made-up everyday object to a sharp-tongued investor:
a sponge that absorbs nothing. The sales logic holds together just long
enough to become ridiculous, and the line closes on its strongest beat.

How the joke is built, beat by beat:
- It opens by addressing the investor directly, confident and a little
  desperate, the way a founder opens a pitch.
- The object is named and invented, and its everyday job is the one thing
  a sponge exists to do: soak things up.
- The failure is total, not partial: it absorbs nothing at all.
- The middle beat reframes a flaw as a feature: it dries in seconds,
  which is only true because it never gets wet in the first place.
- The close turns the sales logic against itself: a lifetime guarantee
  is worth offering precisely because the product will never once do
  its job, so the guarantee can never be called in.
"""

import os

ENTRY = (
    "Investors, meet the UnSponge: absorbs nothing, dries in seconds, "
    "and carries a lifetime guarantee \u2014 because it will never once "
    "do its job."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(ENTRY))
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
