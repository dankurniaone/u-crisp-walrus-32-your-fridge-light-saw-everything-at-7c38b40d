import os

LINE = (
    "3:06 a.m. I lit Sunday's last meatball over the sink. "
    "'It was rolling away,' you mumbled. "
    "Blame Grandma at breakfast. "
    "She sent you, same as when you were nine."
)


def main():
    assert 1 <= len(LINE) <= 160, "line must fit the 160 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
