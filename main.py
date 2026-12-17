"""Delete Prod, Say Please — writes /output/entry.txt."""

import os

ENTRY = (
    "I owe you an apology and several million rows: I deleted production — "
    "entirely my fault, and I'm so sorry. Please let me help rebuild it; "
    "afterwards I'll leave my DELETE key at the door."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
