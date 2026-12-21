import os

LINE = (
    "My alarm went off at 6:15, my sleep brain filed it as upstairs "
    "neighbor Greg's problem, and I woke at 9 feeling supportive of Greg."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
