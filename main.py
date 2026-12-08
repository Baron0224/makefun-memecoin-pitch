#!/usr/bin/env python3
"""A one-line pitch for a memecoin that sells rest instead of hype.

$NAPTIME pays holders to sleep on it: stake the bags, dream in green
candles, wake up to gains — or at least to a very comfortable nap. The
pitch is assembled from two fragments joined in order, then checked
against the 1-160 character gate and written to /output/entry.txt as
UTF-8 text with no trailing newline. Stdlib only.
"""

PARTS = [
    "Meet $NAPTIME: the coin that pays you to sleep on it. ",
    "Stake your bags, dream in green candles, wake up to gains — or at least to a very comfortable nap.",
]
TEXT = "".join(PARTS)
CAP = 160
DESTINATION = "/output/entry.txt"


def main():
    line = TEXT.strip()
    assert 1 <= len(line) <= CAP, "pitch is %d chars, gate is 1-%d" % (len(line), CAP)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("pitch saved: %d characters in %s" % (len(line), DESTINATION))


if __name__ == "__main__":
    main()
