"""Santa's funniest excuse for a Christmas gift mix-up involving house 14 Elm and line 207."""

import os

ENTRY_TEXT = (
    "Ho ho—my bad, Maya at 14 Elm! Rudolph fogged my bifocals on line 207, "
    "swapping your trampoline for Grandpa's hip brace; bright side, "
    "he just stuck a backflip and won't trade back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
