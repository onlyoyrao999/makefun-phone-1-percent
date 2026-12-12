import os

LINE = "My phone hit 1%, whispered 'tell my charger I loved her,' and died before I could say it back."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
