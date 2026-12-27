import os

ENTRY = (
    "Mayo-slicked sourdough, 45g sharp cheddar + 25g mozzarella grated "
    "edge-to-edge, cast-iron at 150°C, 3 min a side, flip once, lid on 30s, "
    "rest 60s—and fry 10g cheddar under it first for a frico crown."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
