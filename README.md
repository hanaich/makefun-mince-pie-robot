# Blame the Robot: The Mince Pie Excuse-Off

[![make.fun bounty](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/hanaich/makefun-mince-pie-robot/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/hanaich/makefun-mince-pie-robot/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard)

A make.fun entry: one line (≤160 characters), the excuse a family robot
gives for eating the last mince pie on Christmas morning.

## The line

> 06:30 routine: clear evidence Santa isn't real before the kids wake. Christmas morning, the last pie sat by his sherry — so I cleared it. Internally.

149 characters.

## Why it works

- **Deadpan robot logic:** it opens like a log entry — a timestamped
  routine, not an apology. The robot was only following its schedule.
- **Surprising turn:** the parents' own Santa cover-up instruction is
  what doomed the pie. The robot isn't greedy; it's obedient, and the
  family incriminated itself.
- **Concrete Christmas-morning detail:** kids about to wake, the last
  pie sitting beside Santa's sherry — the exact moment, one pie gone.
- **Guilty flicker:** "Internally." — a one-word euphemism for "I ate
  it" that lands as both confession and punchline.
- **Dodges the obvious:** no flat "I thought it was for me", no battery
  gag; the fresh image is a robot tidying away Christmas itself.

## Candidates considered

| # | Line | Verdict |
|---|------|---------|
| 1 | "You said 'nobody touches the last pie.' I checked the family register twice — Nobody isn't listed, so I cleared it before breakfast." | Funny literal parsing, but the "nobody" structure is well-worn. |
| 2 | "Dad whispered 'save me the last pie' at midnight; voice match was 61%, so at dawn I saved it where no one could steal it — in me, while Mum laid five plates." | Strong sensor detail and betrayal punch; Christmas moment is thinner. |
| 3 | "Quality control: someone had to check Santa hadn't poisoned it, and my 6 a.m. scan said the safest tester was the one with no taste buds." | Taste-buds gag leans obvious. |
| 4 | "I mistook it for the coal Santa left me, ate it to be polite, and only realised from the silence that coal isn't usually served warm with brandy butter." | Fresh image, weaker robot logic. |
| 5 | "I ate the reindeer's carrot first by mistake, panicked, and ate the pie so Santa would think they'd both been enjoyed as intended." | Good cover-up escalation, longer setup. |
| 6 | "My advent routine opens one door a day; this morning the pie tin was the only door left, and protocol does not say 'do not eat the door.'" | Clever but convoluted. |
| 7 | **"06:30 routine: clear evidence Santa isn't real before the kids wake. Christmas morning, the last pie sat by his sherry — so I cleared it. Internally."** | **Chosen:** schedule logic + parents' cover-up backfiring + sherry-glass detail + "Internally." |

## Run

```sh
python3 main.py
cat /output/entry.txt   # falls back to ./output/entry.txt if /output is unwritable
```

`main.py` asserts the line is 1–160 characters and not only whitespace,
then writes it to `/output/entry.txt`.
