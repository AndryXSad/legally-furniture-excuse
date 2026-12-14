"""Write one oversleeping excuse for the make.fun judge.

Design: a single concrete scene (a cat asleep on the narrator's face)
turned into a mock-legal status, so the excuse explains both why the
narrator could not get up and why work was impossible, in one line.
"""

import os

LINE = (
    "My cat Miso slept on my face till noon; legally I was furniture, "
    "and furniture doesn't attend meetings."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
