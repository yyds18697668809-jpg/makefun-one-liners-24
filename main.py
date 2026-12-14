import os

LINE = (
    "Sorry — every time I thought about it, I did something adjacent "
    "instead: renamed the file, tidied the folder, replied-all. Three "
    "small completions, and my brain filed the deadline itself under done."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(len(LINE), len(LINE.split()))
    print(LINE)


if __name__ == "__main__":
    main()
