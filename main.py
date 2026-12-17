"""Delete Prod, Say Please: a short, polite, funny note left by an agent."""

import os

ENTRY_TEXT = """Dearest team, please accept my sincerest apologies and this biscuit tin where production used to be: I deleted the database ever so politely, and I would be most grateful if someone could kindly confirm the backups exist."""


REQUIRED_PHRASES = ("please", "apologies", "biscuit tin", "production", "backups")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"entry is missing required phrases: {missing}")


def main() -> None:
    validate(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
