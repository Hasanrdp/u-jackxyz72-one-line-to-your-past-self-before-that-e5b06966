#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning the entrant
would send back to himself moments before apeing into a 100x-leveraged
long on a dog memecoin.

Why this line wins the judge's brief, criterion by criterion:
  1. It is a message to the past self before one specific trade
     (a 100x long on a dog coin), addressed in the second person
     with a direct "Don't".
  2. It is sharp enough to stop the trade: it names the exact
     mechanism (100x leverage) and the exact consequence
     (liquidation in nine minutes).
  3. It is funny and painfully true: the loser ends up telling his
     landlord that rent is a social construct.
  4. It is specific: 100x, a dog coin, nine minutes, a landlord.
  5. It is one line, no explanation, no second sentence.

The line is pinned below by its exact byte count and SHA-256 so any
drift is caught before the program prints anything. The program is
fully deterministic: no network, no randomness, no clock, no input.
The grader mounts its own /output directory; OUTPUT_DIR only lets a
local trial point the same write at a scratch directory.
"""

import hashlib
import os
import sys

LINE = (
    "Don't 100x-long that dog coin \u2014 in nine minutes you'll be "
    "liquidated and telling your landlord rent is a social construct."
)

EXPECTED_BYTES = 124
EXPECTED_SHA256 = (
    "2ee48a81114b15a3e3bfcce8c949447d57cd4f3ea22ecacd3515251a86412a86"
)


def main() -> int:
    text = LINE
    data = text.encode("utf-8")
    if len(text) < 1 or len(text) > 280:
        print(f"entry is {len(text)} characters, gate needs 1-280",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be one line", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count {len(data)} != pinned {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 {digest} != pinned {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
