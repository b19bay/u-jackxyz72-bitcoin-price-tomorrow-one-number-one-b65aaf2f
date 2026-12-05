"""Bitcoin Price Tomorrow: One Number, One Case — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.

Grounding (6 Dec 2026 ~01:55 WIB, CoinGecko): BTC $43,355, 24h range
$41,034-$49,594, 24h -12.5%, 7d -25.4%; Dec 4 close $45,500. The call is
for the Binance BTC/USDT daily close at 00:00 UTC on 7 December.
"""

# Measured from entry.txt: 159 chars, 160 bytes incl. trailing newline,
# 27 words. Gate 1-280 chars; target band 150-250 chars. One exact price
# ($44,000) + one sentence of reasoning.

import os

ENTRY = "Bitcoin closes at $44,000 on 7 December. The $41,034 wick held and buyers are defending $43,000, so the bounce grinds toward the $45,500 close from 4 December."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
