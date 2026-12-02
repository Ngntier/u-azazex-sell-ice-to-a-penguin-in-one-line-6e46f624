"""Sell ice to a penguin in one line.

The pitch: the salesman turns the penguin's own climate into the
selling point -- at the penguin's address the ice can never melt, so
it is the one purchase that outlasts everything else the penguin owns.
"""

import os

LINE = (
    "This isn't ordinary ice, sir -- it's small-batch and hand-chipped, "
    "and at your address it will outlive your mortgage, your marriage, "
    "and quite possibly you. One block, yours forever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
