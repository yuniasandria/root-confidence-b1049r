"""Print a three-word production outage alert with its reason."""

import os
from pathlib import Path

ALERT = "Intern Has Root (he's very confident)"


def emit(text):
    target = os.getenv("ENTRY_OUT")
    if target:
        Path(target).write_text(text + "\n", encoding="utf-8")
    elif os.getenv("MAKEFUN_OUTPUT_DIR"):
        folder = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
        (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    head = ALERT.split("(", 1)[0].strip()
    assert len(head.split()) == 3 and len(ALERT) <= 140
    emit(ALERT)
