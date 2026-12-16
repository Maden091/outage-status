MAX_LENGTH = 140
ENTRY = "Investigating: The database is awake, the on-call engineer is crying, and we are calling it 'elevated latency'."


def validate(text: str) -> str:
    """Ensure ENTRY is a non-empty single line of at most MAX_LENGTH characters."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("ENTRY must be a non-empty string.")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line.")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"ENTRY exceeds {MAX_LENGTH} characters ({len(text)}).")
    return text


def main() -> None:
    line = validate(ENTRY)
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
