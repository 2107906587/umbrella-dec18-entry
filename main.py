#!/usr/bin/env python3
"""
One-line entry for: "The Funniest One-Line Excuse Your Umbrella Gave
for Vanishing in the Rain"

Joke construction
-----------------
The prompt asks for an excuse in the umbrella's own voice, so the line
is written as a confession, not as the owner complaining about losing
an umbrella. That distinction matters: the umbrella has to sound like
it made a decision, ideally a slightly selfish one, rather than like
an object that was merely misplaced.

The first draft leaned on the stock "left in a taxi" angle. Revision
one drops it for a fresher grievance: the owner only remembers the
umbrella when rain is forecast, so the umbrella pre-emptively leaves.
The concrete details are the 8:12 forecast and the 90% figure -- a
specific moment and a specific number instead of a vague "that
morning" -- and the punch is saved for the last three words, "left
first", which reframe the vanishing as the umbrella dumping its
owner before the owner can use it again. That reversal is the whole
gag; adding a second reason (wind, a bent rib, the taxi) would split
the laugh.

Rejected angles
---------------
- Fear of wind / flipping inside-out: very familiar, and it makes the
  umbrella sound merely scared rather than funny.
- Broken ribs: a decent pun, but "rib" jokes about umbrellas are
  well-worn and the pun tends to arrive before the twist.
- Borrowed forever: that is the borrower's excuse, not the umbrella's,
  so the voice would be wrong for this bounty.
- Puddle envy: cute, but it needs explaining, and an explanation in
  the middle of a one-liner usually flattens the ending.

Character-count notes
---------------------
Recent winning one-liners tend to land around 90-140 characters, well
under this bounty's 280-character cap. The draft below sits in that
band: long enough for one specific scene, short enough that the final
words still land as a surprise. Revision two cut the explanatory
"knew you'd finally" phrasing down to the leaner "the only time you
remember I exist", which keeps the grievance, drops three words, and
lets the sentence run straight into the punch without a subordinate
clause slowing it down. Final count: 95 characters.
"""

import os

# The entry itself: one line, umbrella-voiced, punch in the last word.
LINE = (
    "Sorry, your 8:12 forecast said 90% rain — the only time "
    "you remember I exist — so I left first."
)


def main() -> None:
    """Write the one-line entry to the expected output location.

    The primary target is /output/entry.txt. If that directory cannot
    be created or written (for example when running locally without
    permission), fall back to ./entry.txt in the current directory so
    the entry is never lost.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
