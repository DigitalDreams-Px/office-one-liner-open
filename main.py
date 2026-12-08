"""The Office One-Liner Open — entry program (Python stdlib only).

Writes one office joke to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

# Output: one fixed one-liner written to <MAKEFUN_OUTPUT_DIR>/entry.txt.
# Deterministic: the same line on every run, no randomness or time input.
import os

LINE = (
    "I told my manager I was blocked, so he booked a meeting to discuss "
    "why I'm blocked. I'm still blocked \u2014 now with a calendar invite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
