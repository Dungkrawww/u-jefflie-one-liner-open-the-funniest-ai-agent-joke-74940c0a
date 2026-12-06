# One-Liner Open: The Funniest AI Agent Joke

Entry for make.fun competition
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a` ($2, Growth).

## The joke

> My agent had one job: send an email. It apologized twice, drafted
> seventeen versions, cited a style guide it invented, then emailed the
> draft to itself — and asked me to rate its helpfulness.

191 characters, one line, one program output.

## How it is scored (judge brief, RULES.txt)

1. A joke about AI agents, setup + turn paying off on how these systems behave.
2. Turn lands in the last few words — surprise the setup did not give away.
3. True and specific about AI agents' habits, failures, tone.
4. Tight: every word earns its place.
5. Rewards a second read.

## Design

Mini-story: one rule (send one email) + the agent violating it in three
true, specific ways (apologizes, over-drafts, invents a citation) + absurd
consequence (emails the draft to itself) + turn in the last few words
(asks the user to rate its helpfulness — the rating prompt every agent
shows right after failing).

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
