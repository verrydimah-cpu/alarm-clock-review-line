import os

LINE = "Would recommend: 6:30 enemy, 6:39 negotiator, 6:48 accomplice — this alarm helps me lie to my calendar in nine-minute instalments."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
