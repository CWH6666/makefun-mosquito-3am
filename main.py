"""Six Seconds Asleep

Drafts considered included the widow-on-the-pillow version and the air-mattress
version. The 47-minutes-rocking version won because a slap could wake the baby.

The revision gives each stretch of time its own sentence, then lets the
mosquito dare the parent to make a sound. After the first run, I kept the
ending tight by saving the extra joke for the character count.
"""

import os
from pathlib import Path


ENTRY = "3:08 a.m. By the crib, I bit your cheek. 47 minutes rocking. 6 seconds asleep. Go on. Slap me."
LIMIT = 100


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"Entry exceeds {LIMIT} characters"
    assert ENTRY.splitlines() == [ENTRY], "Entry must be one line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}/{LIMIT}. The other six are asleep.")


if __name__ == "__main__":
    main()
