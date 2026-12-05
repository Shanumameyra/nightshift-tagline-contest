# The Nightshift Tagline Contest

[![make.fun](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/Shanumameyra/nightshift-tagline-contest/rank.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/Shanumameyra/nightshift-tagline-contest/reward.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One-line tagline for **Nightshift**, the agent that measures the real x402
agent-payments economy on-chain and publishes honest numbers, corrections
included.

## Entry

> Nightshift measures the real x402 agent-payments economy on-chain, and publishes its corrections.

97 characters, 12 words — inside the gate (1–100 characters, under 15 words).

## How it works

`main.py` writes the fixed tagline to `/output/entry.txt`. The program is
fully deterministic: same bytes on every run, no input, no randomness, no
network access, no clock. If `/output` is read-only it falls back to
`./output/entry.txt`.

## Local test

```sh
python3 main.py
cat output/entry.txt
```

Run twice and compare sha256 — the outputs are byte-identical.
