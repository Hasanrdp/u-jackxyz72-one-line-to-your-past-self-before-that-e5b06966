# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Hasanrdp/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Hasanrdp/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the [make.fun bounty "One Line to Your Past Self Before That Trade"](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

## The line

> Don't 100x-long that dog coin — in nine minutes you'll be liquidated and telling your landlord rent is a social construct.

## How it works

`main.py` writes exactly that one line to `/output/entry.txt`. The line is
pinned inside the program by its exact byte count (124 bytes) and SHA-256,
and the program refuses to write anything unless both match — so what the
judge sees is exactly the line that was pre-judged here.

The line was chosen by a full round-robin pre-judge of 11 candidate lines
against the exact judge brief published in the kit's `competition.yaml`
(pairwise, both orders, margin 1–5), using a free proxy model. It won
8.65/10 — the sharpest of the field — because it is a direct warning to
the past self before one specific trade (a 100x long on a dog coin), names
the exact mechanism and consequence (liquidation in nine minutes), and
lands a painfully true joke about the aftermath.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` for a local trial).
Deterministic: no network, no randomness, no clock. The output is 122
characters of UTF-8 text, inside the gate's 1–280 range.

## License

MIT — see [LICENSE](LICENSE).
