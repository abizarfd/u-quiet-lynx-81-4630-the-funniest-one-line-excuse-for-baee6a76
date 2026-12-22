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


def audit_variants():
    """Sparring lines written for this audit, each with why it loses.

    The two judged losers come first, then twelve fresh sparring
    excuses in other angles. Every one is checked against the same
    bar the winner cleared: one joke, a concrete person or moment,
    an excuse that could be said out loud, and a twist saved for
    the final word instead of spent in the middle.
    """
    judged_losers = [
        (
            "B",
            "I tried to change at 9:04, but my cat, acting as HR, "
            "rejected the request and scheduled a mandatory nap.",
            "instant laugh and a clean last word, but cats running "
            "the household is the cluster half the field will send",
        ),
        (
            "C",
            "My alarm and I fought at dawn; these pajamas are our "
            "peace treaty, and neither side may break it before "
            "midnight.",
            "fresh metaphor, yet nobody could say it to a neighbour "
            "with a straight face, so it reads as a slogan",
        ),
    ]
    sparring = [
        (
            "S1",
            "My jeans are in the wash, my shirt is in the wash, "
            "and my dignity left with the spin cycle.",
            "laundry cluster, and the joke is a list, not a scene",
        ),
        (
            "S2",
            "I work from home and my camera has been off since "
            "March, so technically this is a suit.",
            "the WFH camera-off cluster in its purest form",
        ),
        (
            "S3",
            "These are not pajamas, they are a fashion statement "
            "nobody else is brave enough to make.",
            "fashion-statement cluster, and it brags instead of "
            "excusing",
        ),
        (
            "S4",
            "I am simply too comfortable to change, and comfort "
            "is a perfectly good reason.",
            "comfort alone is the excuse everyone else is giving",
        ),
        (
            "S5",
            "The delivery driver has seen me like this three "
            "times, so changing now would only confuse him.",
            "delivery-driver cluster, plus the twist arrives "
            "before the last clause",
        ),
        (
            "S6",
            "My grandmother knitted these, and taking them off "
            "before lunch would break her heart twice.",
            "warm, but twice is doing no work and nothing funny "
            "actually happens",
        ),
        (
            "S7",
            "I got dressed at eight, sat on the bed for one "
            "minute, and woke up legally a different person.",
            "the one-minute bed trap is relatable but the legal "
            "person twist explains itself to death",
        ),
        (
            "S8",
            "Since 6:40 one sock has been missing, and I refuse "
            "to give the other one the satisfaction of trousers.",
            "closest sparring rival, but a sock cannot appoint "
            "anyone to anything, so the duty is missing",
        ),
        (
            "S9",
            "My toddler used my only clean shirt as a napkin for "
            "jam, so I am now dressed for breakfast.",
            "good scene, weaker ending: breakfast repeats the "
            "setup instead of turning it",
        ),
        (
            "S10",
            "The plumber is coming at some point today, and "
            "pajamas are my waiting-room uniform.",
            "waiting-for-someone is a reason to stay home, not "
            "a reason for the pajamas themselves",
        ),
        (
            "S11",
            "I promised the dog a lazy day, and he has been "
            "checking my outfit every hour since.",
            "sweet, but dogs checking outfits is the cat cluster "
            "wearing a different collar",
        ),
        (
            "S12",
            "Changing would mean admitting the day has started, "
            "and I have not signed that paperwork.",
            "paperwork gag is tidy, yet it is an attitude, not "
            "an event with another person in it",
        ),
    ]
    rows = []
    for label, text, reason in judged_losers + sparring:
        rows.append(
            {
                "label": label,
                "chars": len(text),
                "inside_gate": 1 <= len(text) <= 200,
                "last_word": text.rstrip(".").rsplit(" ", 1)[-1],
                "reason_it_loses": reason,
            }
        )
    return rows


def run_audit():
    """Print the audit table and confirm the winner still fits."""
    print("winner chars:", len(LINE), "gate 1-200:", 1 <= len(LINE) <= 200)
    print("winner last word:", LINE.rstrip(".").rsplit(" ", 1)[-1])
    for row in audit_variants():
        print(
            row["label"],
            row["chars"],
            "gate" if row["inside_gate"] else "OUT",
            "ends:" + row["last_word"],
            "-",
            row["reason_it_loses"],
        )
    return 0


def main(argv):
    if argv == ["--audit"]:
        return run_audit()
    if argv:
        print("usage: main.py [--audit]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
