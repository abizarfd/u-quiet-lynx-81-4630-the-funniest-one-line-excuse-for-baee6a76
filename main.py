"""One-line excuse for wearing pajamas all day.

The winning line was picked by local pairwise A/B judging, both
orders, over three different angles:

  A (winner): a neighbour's kid appoints the speaker grand marshal
     of her pajama parade at breakfast; he will not resign.
  B: a cat acting as HR rejects a 9:04 change request.
  C: pajamas as a peace treaty after a dawn fight with the alarm.

Standings: A 4-0, B 2-2, C 0-4. A wins because it is one concrete
human scene with a specific person and moment, the excuse is a duty
rather than laziness or comfort, and the twist lands on the final
word. B is instantly funny but the cat-as-boss frame is a crowded
cluster. C is original wording, yet it is a metaphor about staying
in bed more than an excuse anyone could actually give out loud.
"""

import os
import sys

LINE = (
    "At breakfast the neighbour's six-year-old appointed me grand "
    "marshal of her pajama parade, and I do not resign from office."
)


def output_path():
    """Where the entry goes: MAKEFUN_OUTPUT_DIR wins, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def write_entry():
    """Write the single line, creating the output folder if needed."""
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def main(argv):
    if argv:
        print("usage: main.py [--audit]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
