# main.py - deterministic one-liner writer for make.fun
#
# This module writes a single-line entry about the "Miniature Zen Garden" pizza
# topping concept. The entry text is invariant across all builds.
#
# The entry string must NOT change: it determines the bounty submission.
#

import os

#: The canonical one-liner entry line (135 characters).
#: Must remain identical across every version of this script.
ENTRY = "Introducing the Miniature Zen Garden: raked parmesan, one whole anchovy meditating on a basil leaf. It's not a topping, it's a lifestyle, and it costs $34."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()