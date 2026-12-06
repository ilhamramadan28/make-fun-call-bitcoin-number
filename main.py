"""Call the Bitcoin number: one definite BTC price for 00:00 UTC on
8 December 2026, plus one sentence of reasoning.

The call is a fixed, researched forecast: BTC was trading at $43,516
(CoinGecko, 6 Dec 2026 ~01:20 UTC, -2.4% in 24h) after weekend
forced selling. The forecast is a modest bounce back above $44,000
as dip buyers defend the $43,000 level and short-covering runs ahead
of Monday's US open.
"""

import os

ENTRY = (
    "Bitcoin: $44,200 at 00:00 UTC on 8 December 2026. "
    "Weekend forced selling drove BTC to $43,516, but dip buyers "
    "defend the $43,000 level and short-covering ahead of Monday's "
    "US open lifts it back above $44,000."
)


def main():
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 chars,
    # not only white space.
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
