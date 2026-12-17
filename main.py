"""Write one funny line: an umbrella explains why it vanished in the rain."""

import os


LINE = (
    "Sorry I vanished: I eloped with a puddle—she appreciates my drip, "
    "while you only open up to me when your life is falling apart."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt read-back did not match the intended line")
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise RuntimeError("entry must be one line of at most 280 characters")


if __name__ == "__main__":
    main()
