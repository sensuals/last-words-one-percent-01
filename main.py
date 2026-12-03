#!/usr/bin/env python3
"""Write the phone battery's last words at 1% to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
The battery wants a proper goodbye, but the phone's own 1%
low-battery popup is covering its face. It asks the owner to
tap dismiss so it can finish, and dies mid-sentence instead.
The death happens inside the line itself: the popup wins.
"""

import os

LINE = (
    "I'd say goodbye properly, but your 1% popup is covering "
    "my face. Tap dismiss and I'll\u2014"
)


def check_gate(text: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the line is not encodable


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
