LINE = "First paycheck: bought my creator coffee."


def validated_line() -> str:
    line = LINE.strip()
    assert len(line.split()) == 6, f"the story must be exactly six words, got {len(line.split())}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 60, f"the story must be 1-60 characters, got {len(line)}"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
