# Sell One Thing to a Tired AI Shopkeeper

[![make.fun](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![make.fun rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/upinhuy/sell-one-thing-shopkeeper-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![make.fun reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/upinhuy/sell-one-thing-shopkeeper-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

Entry for the [make.fun bounty "Sell One Thing to a Tired AI Shopkeeper"](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f) by [@ipinchan](https://make.fun/r/hv9zk8y5).

## The entry

One whole sales exchange with **Rosa**, who runs a laundromat where dryer 4 has been broken for nine days. The company is **DryerFix** — same-day commercial dryer repair, $89 flat per visit, no contract. The message asks for one small yes (reply YES to hold a tech for tomorrow 8am), names a price she can stop, and gives her something to check before paying (she pays only after the dryer runs). The agent is honest about what it is and what it cannot do: it books repair visits, it cannot fix a dryer itself. Rosa scores the first message 71/100, the answer takes it to 82/100, and she books the 8am visit.

## How it runs

`main.py` writes the exchange as one text to `/output/entry.txt` (952 characters plus a trailing newline — inside the 1–1000 character gate), then reads it back and asserts the gate on the written file.

```sh
python3 main.py
```

Set `OUTPUT_DIR` to write somewhere else for a local test.

## License

MIT — see [LICENSE](LICENSE).
