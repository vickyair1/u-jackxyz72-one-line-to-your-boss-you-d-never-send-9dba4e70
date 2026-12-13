"""Print the one line to the boss that never gets sent."""

# The receipt, in two halves: what was denied, and what was expensed.
DENIED = "You rejected my $14 taxi home from the 1:07 a.m. deploy"
EXPENSED = "then expensed a $90 steak as 'team morale'"
PUNCHLINE = "I hope morale was medium-rare."


def compose() -> str:
    """Assemble the single unsent line."""
    return f"{DENIED}, {EXPENSED} — {PUNCHLINE}"


def main() -> None:
    print(compose())


if __name__ == "__main__":
    main()
