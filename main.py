"""One-Line Office Jokes entry: writes the winning one-liner to /output/entry.txt."""

import os

TEXT = (
    "Our lift stops on every floor except mine, "
    "which HR calls wellness and my knees call a hostile work environment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
