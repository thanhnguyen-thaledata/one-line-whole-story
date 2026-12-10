"""Write the single-line story entry to the configured output folder."""

import os
from pathlib import Path


def build_story():
    opening = (
        "For twenty years, the stunt double took the star's falls, "
        "fires, and even his wedding kiss; "
    )
    closing = (
        "at the star's funeral, the widow asked him to stay for dinner: "
        "'You're the one who was actually there.'"
    )
    return opening + closing


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(build_story(), encoding="utf-8")


if __name__ == "__main__":
    main()
