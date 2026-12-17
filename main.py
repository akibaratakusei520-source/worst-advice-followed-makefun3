# One line, at most 140 characters.
import os

LINE = (
    "'Just wing the wedding speech, sincerity beats prep' - "
    "I winged it, cried, and thanked the caterer as the bride."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
