"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to /output/entry.txt.
The gate requires UTF-8 text, 1-200 characters, not whitespace-only.
"""

import os

ENTRY = (
    "Yesterday I was rent, groceries and dignity; today I'm $7.18, "
    "a crumpled ATM slip, and the $240 jacket you swore was "
    "'basically free at 40% off.'"
)


def validate(entry: str) -> str:
    """Enforce the bounty gate before anything touches disk."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be whitespace-only")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    # Round-trip through UTF-8 so a bad encoding fails here, not at the gate.
    entry.encode("utf-8").decode("utf-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
