import os

LINE = "Sorry I'm late: I lost a right-of-way dispute to a goose."


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry outside the 1-180 character gate")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    LINE.encode("utf-8")  # gate is UTF-8 text
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
