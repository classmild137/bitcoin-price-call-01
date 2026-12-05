#!/usr/bin/env python3
"""Bitcoin Price Call entry: one number, one case.

Call (researched 2026-12-05, ~09:50 UTC / 16:50 WIB): BTC $45,100 at
21:00 WIB (14:00 UTC) on 5 December 2026. Live data at research time:
CoinGecko BTC $44,461, -12.1% in 24h; Kraken hourly candles show the
selloff bottomed at $43,066 (02:00 UTC) and price reclaimed $44,400,
with an hourly high of $45,362 (08:00 UTC). The call: sellers spent,
slow grind back toward the $45,300 resistance lands at $45,100 by
evening. Single number, named levels, risk stated, no hedge.
Target hour: 21:00 WIB = 14:00 UTC on 5 December 2026.
"""
import os

CALL = (
    "BTC $45,100 at 21:00 WIB on 5 Dec. After a 12% selloff it bottomed "
    "at $43,066 and reclaimed $44,400, with hourly highs touching "
    "$45,362. Sellers are spent; the grind back toward the $45,300 "
    "resistance lands at $45,100 by evening. Risk: a fresh break below "
    "$43,000 voids the call."
)


def main():
    # Gate: entry.txt must be 1-280 chars of UTF-8, not only whitespace.
    # The call is a fixed string: the program is deterministic by design.
    assert 1 <= len(CALL) <= 280, f"call is {len(CALL)} chars, over the 280 cap"
    assert CALL.strip(), "call must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(CALL)} chars")


if __name__ == "__main__":
    main()
