import os

LINE = "3:07 AM status: down $41. Panic-sold your rent, bought it back $12 higher — congrats, I'm your landlord now."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
