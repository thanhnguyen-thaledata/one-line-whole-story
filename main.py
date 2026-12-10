import os
from pathlib import Path

# One Line, One Whole Story: character, turn and an ending that lands, in one line.
STORY = (
    "For twenty years, the stunt double took the star's falls, fires, "
    "and even his wedding kiss; at the star's funeral, the widow asked "
    "him to stay for dinner: 'You're the one who was actually there.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
