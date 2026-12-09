#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "Small Refactor, 214 Files, One Line"
($2, https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Judge brief: the funniest commit message an AI agent could write after its 'small refactor' quietly touched 214 files. Deadpan understatement, absurd diff stats, a cheerful sign-off that admits nothing.
"""

import os
from pathlib import Path

LINE = (
    "Minor cleanup: 214 files touched, 0 lines changed, 3 services down — but the commit message says 'small refactor', so we're fine."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
