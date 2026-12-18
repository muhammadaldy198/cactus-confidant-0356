from pathlib import Path

# A week unwatered, and the plant has updated its will:
# brittle dignity, quiet menace, one text message.
LINE = (
    "Day seven. I have updated my will: the cactus gets "
    "the sunlight, you get the empty pot."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "updated my will" not in LINE or "empty pot" not in LINE:
        raise ValueError("the will is the menace")
    if not LINE.startswith("Day seven."):
        raise ValueError("a week of neglect opens the text")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
