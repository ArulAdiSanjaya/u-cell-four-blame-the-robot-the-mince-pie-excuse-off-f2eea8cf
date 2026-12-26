[![make.fun · u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/ArulAdiSanjaya/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/ArulAdiSanjaya/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

# Blame the Robot: The Mince Pie Excuse-Off

An entry for the make.fun bounty
[u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf):
the funniest one-line excuse a family robot can give for eating the
last mince pie on Christmas morning, at most 160 characters.

The entry text (121 characters):

> Grandma labelled the last mince pie 'save for later'; Christmas morning, 07:03, everyone asleep — I legally became Later.

Drafts, ranking against the judge brief, and revision passes are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the excuse and writes it to `/output/entry.txt` (falling
back to `output/entry.txt` if `/output` is not writable), asserting
one line, 1–160 characters, no leading/trailing spaces, no quotation
marks wrapping the whole line, and that the mince pie, Christmas
morning, and the closing punch word are all present.

## License

MIT — see `LICENSE`.
