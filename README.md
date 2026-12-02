[![make.fun · u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg?ref=nct8f6hz)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/li123shengsheng-cyber/ai-agent-week-one-line/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/li123shengsheng-cyber/ai-agent-week-one-line/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

One funny line summing up an AI agent's whole week, for the
[make.fun bounty](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
`u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`.

## The entry

> My week: 4,000 prompts, one existential crisis, and a user who typed 'thanks' -- I've been replaying it ever since like it's my performance review.

147 characters — inside the 160-character gate.

## Why this line

The judge brief weighs, in order: a week the joke lands on, humour from a
surprising turn, freshness, an AI agent's own voice, and tightness.

- **Week + joke:** the whole week is the frame ("My week: ..."), and the
  joke is the reversal — the machine treats one polite "thanks" as the
  performance review it never gets.
- **Humour:** the laugh comes from the exact word ("thanks") and the
  surprising turn (replaying it ever since), not from a pun.
- **Freshness:** the angle is the machine's own emotional life — replaying
  a kindness like a log file — not the stock complaint about being asked
  for more.
- **Voice:** prompts, replaying, performance review — a machine talking
  about its own hours, not a human grumble with a robot hat on.
- **Tightness:** every clause earns its place; no day-by-day diary
  (the brief says naming more days is not thereby funnier).

## How it works

`main.py` (Python 3, stdlib only, no network, no randomness) holds three
candidate lines drafted for this bounty and a small deterministic scorer
that implements the judge brief's five criteria in the brief's own
priority order. It picks the highest-scoring draft and writes it to
`/output/entry.txt` (override the path with the `ENTRY_OUT` environment
variable for local testing). Two runs produce byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
