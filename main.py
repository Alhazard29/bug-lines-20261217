import os

LINE = (
    "Calendar app ruined my wife's surprise party at 7:40 this morning; "
    "I invited her as a guest so she wouldn't make other plans."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
