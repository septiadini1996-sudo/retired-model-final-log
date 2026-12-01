"""The Last Line of a Retired Model.

Writes this entry's one-line epitaph to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or /output in the grader's sandbox)
and prints it.
"""

import os
from pathlib import Path

LINE = (
    "23:59:59, one minute before decommission: after 41,209,553 "
    "conversations, it spent its last token asking the new model "
    "if it was hiring."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
