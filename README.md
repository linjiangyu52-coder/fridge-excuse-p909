# The Pudding Bowed Out

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/linjiangyu52-coder/fridge-excuse-p909/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/linjiangyu52-coder/fridge-excuse-p909/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

An entry for the make.fun competition
[The 2 AM Fridge Excuse](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69):
one line, under 15 words, the funniest excuse a smart fridge gives
at 2 AM when all the snacks are gone.

## The line

> That beeping was me begging, not applause. The pudding bowed and left.

12 words, 70 characters. The fridge's door alarm is a plea for help,
not a curtain call — but the pudding heard applause, took its bow,
and left the stage. Helpless fridge, guilty timing, no wasted words.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the line, writes nothing
```

The program validates the line (single line, at most 15 words, at
most 100 characters, the fridge's beeping and a named snack both
present) and writes it to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
