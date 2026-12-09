#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, one exact
invalidation price. Pure standard library only.

Market context (checked 2026-12-09 ~08:20 WIB / 01:20 UTC):
- ETH ~$1,433, down ~14% over the past 7 days; Dec 8 range $1,407-$1,467.
- Bitcoin ~$47,500, down ~21% over the past 7 days; Crypto Fear & Greed
  index at 7 (extreme fear).
- Direction: DOWN. Catalyst: Bitcoin breaks below $47,000 and drags ETH
  through its $1,407 support, with extreme fear keeping dip-buyers sidelined.
- Invalidation: an ETH daily close above $1,467 (the Dec 8 high).
"""

import os

CALL = (
    "ETH falls tomorrow as Bitcoin breaks below $47,000 and drags ETH "
    "through its $1,407 support, with extreme fear (index 7) keeping "
    "dip-buyers sidelined. Invalidated if ETH closes the day above $1,467."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars, must be 1-240"
    assert text.strip(), "call must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
