"""AI Coworker One-Liner Sprint entry."""

LINE = "My AI coworker cleared my calendar, then scheduled a meeting to celebrate."


def main() -> None:
    with open("output.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
