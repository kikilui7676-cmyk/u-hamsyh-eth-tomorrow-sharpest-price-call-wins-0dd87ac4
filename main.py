"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH price call for the next trading day
(Dec 10, 2026) to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call is built from fresh market data pulled at build time
(9 Dec 2026, ~09:00 WIB / ~02:00 UTC):

  * ETH $1,432.72 (+0.24% / 24h), 48h range $1,409.11 - $1,503.46
  * BTC $47,650 (+1.73% / 24h) -- BTC leading, ETH lagging
  * Catalyst: FOMC decision today 19:00 UTC + 14-day spot ETF
    outflow streak (the two live forces named across the field)

Structure of the call, per the bounty description (one or two
sentences, max 240 characters; commit to a direction, name one key
catalyst, give an exact invalidation level):

  * Trigger: $1,409 -- the 48h low, the nearest decisive level
    below the current price ($1,432.72).
  * Target: $1,372 -- a close at that level on Dec 10, ~4.2%
    below the current price, inside the 48h range width (~6.7%).
  * Invalidation: $1,505 -- just above the 48h high ($1,503.46).

The entry was chosen by a 20-candidate pairwise elimination
tournament (sharpness / specificity / plausibility in a 3-second
read); this line is the tournament winner, revised twice after
selection: the invalidation was made close-based (wick-proof) and
the catalyst clause was tightened into a single causal chain
(FOMC hold -> outflow streak extends).

Stdlib only. Deterministic: the output is a fixed string, so every
run writes byte-identical output.
"""

import os

ENTRY = (
    "ETH breaks $1,409 and closes Dec 10 at $1,372 \u2014 "
    "a hawkish FOMC hold extends the 14-day spot ETF outflow streak. "
    "Wrong if ETH closes above $1,505."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
