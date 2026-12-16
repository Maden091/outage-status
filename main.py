ENTRY = "At 3 a.m., one engineer and cold coffee are negotiating a truce with a stubborn database."


def main() -> None:
    if (
        not isinstance(ENTRY, str)
        or not ENTRY.strip()
        or len(ENTRY) > 140
        or "\n" in ENTRY
        or "\r" in ENTRY
    ):
        raise ValueError("ENTRY must be a non-empty single line of at most 140 characters.")

    print(ENTRY)

    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
