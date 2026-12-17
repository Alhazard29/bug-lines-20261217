import os
from pathlib import Path

LINE = (
    "Calendar app ruined my wife's surprise party at 7:40 this morning; "
    "I invited her as a guest so she wouldn't make other plans."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        LINE + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
