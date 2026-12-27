"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "Every Sunday you meal-prep five identical chicken boxes labelled "
    "Monday to Friday, eat Monday, and abandon Tuesday through Friday "
    "for me to raise into archaeology."
)


def main():
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
