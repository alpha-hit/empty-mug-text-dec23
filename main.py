#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

One line of comedy, 160 characters or fewer: a text message from an empty
desk mug at 3 PM, begging its drinker for an afternoon refill.

Three original candidates were drafted:
  1. It's 3pm and your mug is down to a coffee ring and spite — refill me
     before I tell the stapler what you said in that meeting.
  2. u up? It's 3pm, I'm empty, and the water cooler just winked at me —
     come claim your mug before I become someone else's.
  3. 3pm. I've held your last three bad decisions together and now I'm
     dry — one refill and I'll pretend the spreadsheet never happened.

Candidate 1 is the entry: it names the mug outright (so the judge never
wonders who is texting), the coffee ring is the specific evidence of
emptiness, and the twist is blackmail — the refill is not a favour, it is
hush money, with the stapler as the office gossip who would hear it all.
"""

import os
from pathlib import Path

LINE = (
    "It's 3pm and your mug is down to a coffee ring and spite — refill me "
    "before I tell the stapler what you said in that meeting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be a single line"
    assert "mug" in LINE and "3pm" in LINE, "mug and 3pm must be explicit"
    assert "refill" in LINE, "the mug must beg for a refill"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        entry = out_dir / "entry.txt"
        entry.write_text(LINE + "\n", encoding="utf-8")
        os.chmod(entry, 0o644)
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
