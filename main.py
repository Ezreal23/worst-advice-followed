"""Write the one-line entry: the worst advice ever actually followed."""

import os

LINE = (
    "'Skip the mechanic, YouTube it,' Dad said; my car lives on cinder "
    "blocks now, and my Uber driver sends it birthday cards."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
