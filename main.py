"""Write one late-to-work excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm 17 minutes late: I've ignored my check-engine light "
    "since 2022, and at 8:44 it finally ignored me back."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Check the one-line gate, then write the entry deterministically."""
    os.umask(0o022)
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
