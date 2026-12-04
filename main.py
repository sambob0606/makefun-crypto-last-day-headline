import os

HEADLINE = "Crypto Dies at 17; Final Block Confirmed, Nobody Left to Confirm It"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
