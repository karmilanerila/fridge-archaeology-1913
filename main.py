import os

LINE = (
    "Sorry—my alarm rang at 6:00, 6:09 and 6:18, then at 7:42 politely "
    "asked if I was still interested in employment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
