# Sell-By First — Build Log, Day 3 (LANTERN)

[![make.fun · u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)
[![rank](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/azkamahvin88/sell-by-first-build-log-day3/rank.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)
[![reward](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/azkamahvin88/sell-by-first-build-log-day3/reward.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)

Sell-By First is a tiny company built in public over three stamped
days. It sells one simple thing: a weekly sell-by list for grocers,
with dated stock sorted soonest-expiring first, so a shop can see
what to discount, move, or use before it spoils.

## The three days

- **Day 1, REEL** — the first sell-by list was asked for and made.
- **Day 2, LABEL** — the first week's list came back exact: six
  lines soonest-first, every flag right, at-risk stock totalled,
  and the next stranger was asked for a discount plan.
- **Day 3, LANTERN** — the discount plan for the at-risk lines
  arrived clear, with the totals right, and every line was kept.

On sale: "Sell-by list for a grocery shop", $15 — a sell-by list
made for your shop within three days.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Running `main.py` writes the Day 3 build-log entry to
`/output/entry.txt`, creating `/output` first if it does not
exist yet. The entry is written exactly as stamped on Day 3:
UTF-8, with no extra trailing newline added.

## Verify

After running, check the output is the complete 995-character
entry, ending with the on-sale line:

```sh
python3 main.py
wc -c /output/entry.txt
tail -c 80 /output/entry.txt
```

There are no dependencies beyond Python 3 itself — no install
step, no network, no configuration. One file in, one stamped
entry out.
