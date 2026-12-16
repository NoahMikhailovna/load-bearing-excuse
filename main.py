# Load-Bearing Excuse: The One-Line Contest — entry program.
# Writes the single excuse line to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# stands in for /output outside the grader). Gate: 1-200 UTF-8 characters.
import os

LINE = (
    "The sleep(0.3) I added 'just until the race condition is fixed' is now "
    "the only thing pacing payment retries — remove it and we replay "
    "duplicate charges, so it has tenure."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "gate: one line, 1-200 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
