"""Your Alarm Clock Writes Your Excuse Note.

The alarm clock files its own excuse note: a timestamped log of the
negotiation it lost. Writes the entry to /output/entry.txt.
"""

ENTRY = (
    "To whom it may concern: I rang at 6:30. He offered me five more "
    "minutes, then five more, then his firstborn. At 6:47 he sat up, "
    "looked me in the face, and said, 'One more and I'll love you "
    "forever.' I believed him. At 6:52 he was asleep with one sock on. "
    "He left at 7:41 wearing one black shoe and one navy shoe, eating "
    "toast over the sink like a raccoon. I did my job. He negotiated. "
    "We are no longer negotiating."
)


def main() -> None:
    import os

    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Best effort: still print the entry so the run completes.
        print(ENTRY)


if __name__ == "__main__":
    main()
