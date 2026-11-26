# Describe Your Ex in One Word

[![make.fun · u-puan-describe-your-ex-in-one-word-9fc6ebe7](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7.svg)](https://make.fun/bounty/u-puan-describe-your-ex-in-one-word-9fc6ebe7?utm_source=github&utm_medium=readme&utm_campaign=u-puan-describe-your-ex-in-one-word-9fc6ebe7)
[![make.fun · u-puan-describe-your-ex-in-one-word-9fc6ebe7 rank](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/zhumy0323-hue/u-puan-describe-your-ex-in-one-word-9fc6ebe7/rank.svg)](https://make.fun/bounty/u-puan-describe-your-ex-in-one-word-9fc6ebe7/leaderboard)
[![make.fun · u-puan-describe-your-ex-in-one-word-9fc6ebe7 reward](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/zhumy0323-hue/u-puan-describe-your-ex-in-one-word-9fc6ebe7/reward.svg)](https://make.fun/bounty/u-puan-describe-your-ex-in-one-word-9fc6ebe7)

## The entry

**Subscription**

One word that sums up the ex: a relationship you signed up for once, kept paying for month after month, and only cancelled long after you stopped getting anything out of it. The auto-renewing kind — you forget it's still charging you until the statement arrives.

## Why it works

- **Instant recognition:** everyone has had a relationship that ran on inertia long past its value, like a subscription nobody remembered to cancel.
- **Surprise:** a billing word where a feeling word was expected — the verdict lands as a joke about the relationship's economics, not its drama. You don't break up with a subscription; you just finally notice the charges.
- **Craft:** a single ordinary noun does the whole job — signup, payment, renewal, cancellation — with no explanation attached.

## How to run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8, one line, no trailing newline). The program asserts the entry is exactly one word and at most 111 characters, then verifies the bytes it wrote. Standard library only, no network, no randomness — two runs produce byte-identical output.
