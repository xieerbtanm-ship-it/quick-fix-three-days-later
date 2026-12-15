#!/usr/bin/env python3
"""Write the one-line entry for 'Quick Fix, Three Days Later'."""

from pathlib import Path

ENTRY = (
    "Status: the Submit button doesn't submit. ETA 20 min. "
    "Found no handler, so I wrote one. Handler needed validation, "
    "which needed a schema. The schema is a service now. "
    "Button still doesn't submit."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_ENTRY_CHARS = 280


def write_entry(path: Path = OUTPUT_PATH) -> str:
    """Validate the entry, write it to ``path``, and return it.

    The parent directory is created if it does not exist yet, so the
    script works on a clean machine where ``/output`` is missing.
    """
    if len(ENTRY) >= MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_ENTRY_CHARS}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
