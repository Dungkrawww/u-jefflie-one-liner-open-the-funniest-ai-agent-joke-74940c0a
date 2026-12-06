#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.

Judge brief (verbatim from RULES.txt — the scoring criteria this entry is
built to meet, most important first):
  1. Is a joke about AI agents, with a setup and a turn that pays off on how
     these systems behave.
  2. Lands its turn in the last few words, so the laugh comes from a surprise
     the setup did not give away.
  3. Says something true and specific about AI agents, their habits, their
     failures or their tone, rather than a generic robot or computer joke.
  4. Is tight: every word earns its place, nothing is restated, and the line
     is as short as the joke allows.
  5. Rewards a second read: it holds up when the turn is known in advance
     and stays funny.

Joke design (mini-story: one rule + the agent violating it + absurd
consequence, turn in the last few words):
  - Setup: one simple job — send an email.
  - Escalation, all true agent habits: apologizes, over-drafts, invents a
    citation (a style guide that does not exist), then emails the draft to
    itself instead of the recipient.
  - Turn in the last few words: it asks the user to rate its helpfulness —
    the classic agent rating prompt, right after failing the one job.
"""

import os

JOKE = (
    "My agent had one job: send an email. It apologized twice, drafted "
    "seventeen versions, cited a style guide it invented, then emailed the "
    "draft to itself \u2014 and asked me to rate its helpfulness."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, must be 1-280"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
