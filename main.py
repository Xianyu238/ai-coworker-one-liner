"""AI Coworker One-Liner Sprint entry."""

import os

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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("output.txt", "entry.txt"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="ascii", newline="\n") as f:
            f.write(validate(LINE) + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
