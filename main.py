"""Balanced brackets checker.

Reads the test file under /input (first file found, or
/input.txt), and for each line writes true/false: only the
six bracket characters count, brackets must close in
reverse order on the same line, empty line is balanced.
Verdicts go to /output/output.txt (and entry/result
aliases) one per line in input order.
"""
import os

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())


def balanced(line: str) -> bool:
    stack = []
    for ch in line:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def read_input() -> str:
    candidates = ["/input/input.txt", "/input.txt", "/input/data.txt"]
    if os.path.isdir("/input"):
        for name in sorted(os.listdir("/input")):
            path = os.path.join("/input", name)
            if os.path.isfile(path):
                candidates.append(path)
    for path in candidates:
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fh:
                return fh.read()
    return ""


def main() -> None:
    text = read_input()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    verdicts = ["true" if balanced(line) else "false" for line in lines]
    os.makedirs("/output", exist_ok=True)
    body = "\n".join(verdicts) + ("\n" if verdicts else "")
    for name in ("output.txt", "entry.txt", "result.txt"):
        with open(os.path.join("/output", name), "w", encoding="utf-8") as fh:
            fh.write(body)
    print(f"wrote {len(verdicts)} verdicts to /output/output.txt")


if __name__ == "__main__":
    main()
