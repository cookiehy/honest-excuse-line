"""Write the honest excuse for missing a deadline to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry — I solved it in my head on Tuesday, then spent three days "
    "dreading the typing, so the work was done, just stored in the one "
    "place you can't open."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
