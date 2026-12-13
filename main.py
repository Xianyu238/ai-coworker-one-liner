"""AI Coworker One-Liner Sprint entry."""

LINE = "My AI coworker cleared my calendar, then scheduled a meeting to celebrate."


def validate(line: str) -> str:
    """Enforce the sprint rules: one ASCII sentence, at most 140 chars."""
    if not line or line.strip() != line:
        raise ValueError("line must be non-empty without surrounding space")
    if any(ch in line for ch in "\n\r\u2028\u2029"):
        raise ValueError("line must be a single line")
    if len(line) > 140:
        raise ValueError("line exceeds 140 characters")
    line.encode("ascii")  # raises if non-ASCII sneaks in
    return line


def main() -> None:
    with open("output.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
