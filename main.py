#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one short text holding exactly two things: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026,
and one sentence of concrete reasoning behind that number.

Pure standard library. The graded text goes to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os

PRICE_CALL = "Bitcoin closes 7 December at $43,480"
REASON = (
    "the three-day capitulation that flushed price to $40,833 on "
    "climactic volume has exhausted sellers, so weekend short-covering "
    "pins the close above the $42,000 breakdown low"
)
ENTRY_TEXT = PRICE_CALL + " - " + REASON + "."

# The sealed scorer only accepts UTF-8 text of 1 to 240 characters.
assert 1 <= len(ENTRY_TEXT) <= 240, len(ENTRY_TEXT)


def output_path():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out.endswith(".txt"):
        out = os.path.dirname(out)
    return os.path.join(out, "entry.txt")


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
