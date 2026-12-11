"""Entrypoint for the one-line late excuse: emits the entry text."""

ENTRY = (
    "I left 30 minutes early — that's exactly how long my car spent "
    "updating its software in the driveway, doors locked, me inside "
    "watching the progress bar."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
