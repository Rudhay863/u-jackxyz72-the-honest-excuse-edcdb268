"""Write one honest excuse for missing a deadline to /output/entry.txt.

The excuse admits the real failure mode instead of inventing an
emergency: the work was mentally drafted (in the shower) but never
typed or sent. It is specific, takes responsibility, and replaces the
missed deadline with a concrete new one ("lands by 3"), which is what
makes it believable rather than a generic apology.
"""

import os
import tempfile

# The bounty gate caps the entry at 280 characters; validate locally so
# an over-long edit fails loudly here instead of at submission time.
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"

LINE = (
    "Sorry, I finished it in the shower, then remembered shower drafts "
    "don't send; the typed version — slightly worse — lands by 3."
)


def _write_atomically(path: str, text: str) -> None:
    """Write ``text`` to ``path`` via a temp file + rename.

    Renaming within the same directory is atomic on POSIX, so a reader
    never sees a half-written entry.txt if the process is interrupted.
    """
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        # mkstemp creates mode-0600 files; make the entry world-readable
        # so a checker running as a different user can still read it.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        # Never leave the temp file behind on failure.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(LINE)} chars, over the {MAX_CHARS}-char gate"
        )
    text = LINE + "\n"
    try:
        _write_atomically(OUTPUT_PATH, text)
    except OSError:
        # Local run without permission to create /output.
        _write_atomically(FALLBACK_PATH, text)


if __name__ == "__main__":
    main()
