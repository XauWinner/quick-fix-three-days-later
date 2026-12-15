import os

LINE = (
    "Day 3 of my 5-minute login fix — great news: the rewrite still locks out 2,847 users, "
    "who formed a book club in the error-page comments, complete with a waiting list and a 2,846–1 vote not to be let back in."
)


def guard(text):
    assert isinstance(text, str) and text.strip(), "entry must be non-empty text"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars; the sealed gate allows 1 to 280"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    return text


def main():
    text = guard(LINE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
