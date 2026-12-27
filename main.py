import os

LINE = "I rang at 6:00, 6:09, 6:18 and 6:27, then he buried me under his pillow; please excuse him — he was late because he attended my funeral."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
