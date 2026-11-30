"""The Funniest Gym Excuse — make.fun bounty u-ronigrv-the-funniest-gym-excuse-59c7324c.

Program writes one line to /output/entry.txt.

Candidates considered (judge brief: plainly an excuse for skipping the gym
today; bigger laugh with a turn and a payoff on the last words; sounds like
something a real person would say; one specific vivid detail; one breath):
  A. "Skipping the gym today — my smartwatch already gave me 10,000 steps for
     pacing the kitchen looking for snacks."
  B. "Can't do leg day — I carried all the groceries in one trip yesterday and
     my arms are still filing a complaint."
  C. "Skipping the gym — I tried to put my trainers on and my cat fell asleep
     on them, and legally I can't move now."

Selection: A. It is plainly an excuse for today; the turn (steps earned by
pacing the kitchen, not by training) is one the reader does not see coming;
the payoff lands on the last words ("looking for snacks"); the detail is one
specific, vivid image; every word works in a single breath. B is solid but
its payoff ("filing a complaint") is a weaker, more familiar gag. C leans on
the well-worn cat-fell-asleep cliché, so it is the least original of the
three.
"""

import os

ENTRY = "Skipping the gym today — my smartwatch already gave me 10,000 steps for pacing the kitchen looking for snacks."


def main() -> None:
    text = ENTRY.strip()
    assert text and not text.isspace(), "entry must not be empty or whitespace only"
    assert text == ENTRY, "entry must not gain or lose whitespace"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
