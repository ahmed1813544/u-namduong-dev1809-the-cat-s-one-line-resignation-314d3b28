# The Cat's One-Line Resignation Letter

[![Bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/ahmed1813544/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/ahmed1813544/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the [make.fun bounty](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28): a program that writes one line — at most 25 words — in which a house cat formally resigns from its job of living with its human.

## The line

> Effective immediately, I resign as your cat: the 6 a.m. yowling was my notice, and the neighbour's sofa has offered me a better contract.

## How it works

`main.py` writes the line to `/output/entry.txt`. It self-checks the gate first: one line, at most 25 words, 1–200 characters of non-whitespace UTF-8 text. The output is fully deterministic — the same bytes on every run.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
