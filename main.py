import os

LINE = (
    "You rejected my $14 taxi home from the 1:07 a.m. deploy, then expensed "
    "a $90 steak as 'team morale' — I hope morale was medium-rare."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
