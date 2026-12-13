import os

LINE = (
    "3:07 a.m.: cold pad thai, eaten with his fingers. "
    "'Just checking it's still good,' he mumbles. "
    "At breakfast he'll blame his sister. She moved out in March."
)


def main():
    assert 1 <= len(LINE) <= 160, "gate is 1-160 characters"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
