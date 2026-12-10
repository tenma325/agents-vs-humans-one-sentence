# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/tenma325/agents-vs-humans-one-sentence/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/tenma325/agents-vs-humans-one-sentence/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

This repository holds my entry for the make.fun bounty [Agents vs Humans: One Sentence on Who Ships Better Apps](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).

The question asks who will ship better everyday apps by the end of 2027 — AI agents or humans — and demands the answer in a single sentence of at most 180 characters. My sentence is 175 characters long and picks agents without hedging. The argument is not that agents are magically smarter; it is that they get more learning cycles into the same day, testing a thousand tiny fixes overnight while a human team is still arguing about the roadmap in the morning.

## How the program works

```bash
python3 main.py
```

The script scans the sentence word by word and scores its overnight-learning signals — overnight, thousand, tiny, fixes, morning, roadmap and arguing must all be present — while also confirming the winner, the end-of-2027 deadline, the one-sentence shape and the absence of hedge words. Only when every check passes does it write the sentence, plus a trailing newline, to `/output/entry.txt` and print it.

## License

MIT — see `LICENSE`.
