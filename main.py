"""Write one honest excuse for missing a deadline to /output/entry.txt."""

import os

LINE = (
    "Sorry, I finished it in the shower, then remembered shower drafts "
    "don't send; the typed version — slightly worse — lands by 3."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without permission to create /output.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
