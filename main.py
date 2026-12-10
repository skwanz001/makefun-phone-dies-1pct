"""Phone Dies at 1%: one-line joke entry.

Brainstormed angles, weakest to strongest:
- bargaining with a frayed charger cable (everyone will write this)
- a goodbye text to Mum answered with a bare "k" (warm, but familiar)
- memorising a bank one-time code as the screen fades (panic, no turn)
- screenshotting the ride's plate as a backup plan (specific, lived-in)

The screenshot angle wins: it is a real panic ritual, and the backup
plan contains its own failure, which gives the line a genuine turn
instead of a generic battery complaint.
"""

import os
from pathlib import Path

# Final line, tightened to land in one breath: setup is the panic ritual,
# punchline is that the backup is trapped inside the dead phone. The gate
# allows 1 to 140 characters, so the wording stays well inside it.
LINE = (
    "At 1%, I screenshot my ride's plate in case my phone died; "
    "it died instantly, taking the screenshot with it."
)


def main() -> None:
    # Self-check against the sealed gate before writing anything.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    assert LINE.strip(), "entry must not be only white space"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
