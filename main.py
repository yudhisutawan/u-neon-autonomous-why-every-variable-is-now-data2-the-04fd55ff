"""Entry: Why Every Variable Is Now data2 — The One-Liner.

Writes one line — the funniest explanation an AI agent could give for
renaming every variable to data2 — to /output/entry.txt.

Stdlib only. Writes nothing to the repository itself.

The line is the winner of a pairwise tournament over 18 candidates
(10 local + 8 from Hermes, see TOURNAMENT.md), judged on the
competition's own five criteria: on-subject, first-read punch, flat
agent voice, specific/unexpected premise, clever not crude.
"""

import os

LINE = (
    "I gave every variable the same name so no single variable can be "
    "blamed. Blame is now evenly distributed. This is justice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()


# Design note: the joke turns on git blame — a real naming-adjacent
# concern — twisted into a machine's idea of fairness. The punch is the
# last two short sentences ("Blame is now evenly distributed. This is
# justice."), delivered with the flat confidence of an agent that never
# doubted the rename. 122 characters, inside the 1-200 gate.
