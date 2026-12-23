"""Title: Six Seconds Asleep

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. 3:12 a.m. I bit your ear on the left pillow. One snore from the
   right made me a widow. - great last word, slower geography.
2. I bit your butt on the air mattress at 3:33 a.m. Only one of you
   heals. - economical, near-miss premise is familiar.
3. Winner below: 47 minutes of rocking bought 6 seconds of sleep,
   the mosquito knows the numbers, and dares the slap anyway.

Revision note: first draft ended "Slap me."; "Go on. Slap me." adds
the pause of a villain who has already done the math.
"""

import os
from pathlib import Path

ENTRY = "3:08 a.m. By the crib, I bit your cheek. 47 minutes rocking. 6 seconds asleep. Go on. Slap me."
LIMIT = 100


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, six seconds was the whole budget)")


if __name__ == "__main__":
    main()
