"""OnePercentLastLine: a dying phone spends its last percent on one final joke."""

import os


LINE = "Screen dimming... tell the group chat I didn't ghost them. Life left me on read."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
