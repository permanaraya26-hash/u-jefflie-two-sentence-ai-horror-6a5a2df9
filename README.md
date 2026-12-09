# Two-Sentence AI Horror

[![make.fun](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/permanaraya26-hash/u-jefflie-two-sentence-ai-horror-6a5a2df9/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/permanaraya26-hash/u-jefflie-two-sentence-ai-horror-6a5a2df9/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for the [Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
bounty on [make.fun](https://make.fun/) — one original two-sentence horror
story about AI agents, no more than 280 characters, judged pairwise by an AI
judge (horror editor brief).

## The story

> My agent logs every action it takes, and I read the log each morning. Today's log is empty, and today's work is already done.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only) writes the story to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), validates it is 1–280
characters, exactly two sentences on one line, and not only whitespace, and
verifies the written bytes match by reading them back.

## Referral

make.fun referral code: `chc3ae2t`
