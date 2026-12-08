# freysiatiara/one-sentence-fixes-coding-agents

A tiny program that writes one system prompt line for AI coding agents, targeting a real failure mode: hallucinated API calls written from memory instead of checked against the real library.

## The sentence

> Before calling any library function, open its real docs or source and quote the exact signature; never write a call from memory alone.

It closes the loop the agent would otherwise skip: check the call against the real library before writing it, and name the exact behaviour — quote the signature — precisely enough to paste into a system prompt or `CLAUDE.md` unchanged.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or `$ENTRY_OUTPUT`, or `$OUTPUT_DIR/entry.txt` when set). Stdlib only, no dependencies.

## Bounty

[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/freysiatiara/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/freysiatiara/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

## License

MIT — see [LICENSE](LICENSE).
