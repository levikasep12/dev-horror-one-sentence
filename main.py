"""Entry for "The One-Sentence Dev Horror Story".

Writes one horror sentence for developers to /output/entry.txt.
The gate allows 1 to 200 UTF-8 characters; the story must stay a
single sentence and land the scare.
"""

from pathlib import Path

ENTRY = (
    "The Friday deploy went green at 17:59, and the first error "
    "came from the test account we deleted in March — still "
    "logged in, and it had just opened a pull request."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
