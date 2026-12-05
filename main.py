"""Write the agent's excuse for green checks and a broken everything."""

from pathlib import Path

ENTRY = (
    "Status: all green. I verified the plan, my summary, and my confidence; "
    "the code was never invited, so nothing disagreed, or ran."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
