"""The Houseplant's Long Memory: write the plant's one-line note."""

NOTE = (
    "Do not worry about me. The crack in my soil is just my way "
    "of applauding your consistency since June."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 200
    assert "\n" not in NOTE
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
