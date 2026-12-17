from pathlib import Path

# A week unwatered, and the plant has found a new confidant:
# brittle dignity, quiet menace, one text.
LINE = (
    "Day seven without water. I've started telling the cactus "
    "your secrets, and honestly, he's a better listener."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "cactus" not in LINE:
        raise ValueError("the cactus stays in the story")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
