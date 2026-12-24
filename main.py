from pathlib import Path

EXCUSE = (
    "Ho ho—oops! The elves sorted gifts by vibes, not names—"
    "so you got Grandpa's nose-hair trimmer, "
    "and he's now riding your glitter unicorn."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
