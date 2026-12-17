import os

LINE = (
    "Dear team, I'm so sorry — I deleted production, all of it, by mistake. "
    "Thank you for your patience; please let me help restore it, fetch coffee, "
    "and hold doors until the backups forgive me."
)

def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
