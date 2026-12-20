"""One-line excuse for calling in sick (max 160 characters)."""

import os

ENTRY = (
    "Sorry, can't come in — I sneezed so hard my smartwatch asked if "
    "I'd been in a car crash, and my cat is now wearing a tiny mask."
)
MAX_CHARS = 160


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
