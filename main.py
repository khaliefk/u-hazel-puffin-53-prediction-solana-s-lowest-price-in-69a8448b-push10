"""Entry for make.fun competition u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. The call was built
from live prints on 2026-12-09 (SOL near $60.30, 24h range $58.55-$61.17):
lower highs at $62.94, $61.17 and $60.75, a triple-tested $58.55 floor, and
a measured move plus 61.8% retrace that both land at $56.78, just above the
Dec 6 demand low at $56.43. The number is frozen in this file; the program
never touches the network.
"""

import os

ENTRY = "$56.74: sell the $60.75 lower high. $58.55 breaks, stops flush to $56.78, the measured move and 61.8% retrace of $52.99 to $62.96, above Dec 6 demand at $56.43."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"length: {len(ENTRY)} characters, written to {out_path}")


if __name__ == "__main__":
    main()
