#!/usr/bin/env python3
"""A one-line pitch for a memecoin that sells rest instead of hype.

$NAPTIME pays holders to sleep on it: stake the bags, dream in green
candles, wake up to gains — or at least to a very comfortable nap. The
pitch is assembled from two fragments joined in order, then checked
against the 1-160 character gate and written to /output/entry.txt as
UTF-8 text with no trailing newline. Stdlib only.
"""

from os import environ
from pathlib import Path

PARTS = [
    "Meet $NAPTIME: the coin that pays you to sleep on it. ",
    "Stake your bags, dream in green candles, wake up to gains — or at least to a very comfortable nap.",
]
TEXT = "".join(PARTS)
CAP = 160
DESTINATION = str(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt")


def main():
    line = TEXT.strip()
    assert 1 <= len(line) <= CAP, "pitch is %d chars, gate is 1-%d" % (len(line), CAP)
    data = line.encode("utf-8")
    with open(DESTINATION, "wb") as handle:
        handle.write(data)
    if Path(DESTINATION).read_bytes() != data:
        raise SystemExit("round-trip check failed for %s" % DESTINATION)
    print("pitch saved: %d characters in %s" % (len(line), DESTINATION))


if __name__ == "__main__":
    main()
