# Text From Dad

[![make.fun bounty](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/nidieys9-cell/text-dad-01/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/nidieys9-cell/text-dad-01/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard)

Entry program for the make.fun competition
`u-ikancesi-text-from-dad-3289d175`: the funniest one-line text a dad
fires back at his kid, at most 160 characters, judged pairwise on humor,
punchiness, authenticity, and originality.

## The line

> Fine, take the truck Saturday. Bring it back full, clean, and with no story that starts with "so technically."

110 characters, one line.

## How it was built

Two rounds of local iteration over a 36-candidate pool:

1. **Round 1 — kill saturated frames.** "Ask your mother," thermostat,
   ALL-CAPS-plus-"Love Dad," resting-my-eyes, wifi-router reboot, and
   Hi-Hungry pun frames were cut first; pure advice without a twist,
   warmth without a laugh, and writerly aphorisms a dad wouldn't type
   were cut next. Eight survivors.
2. **Round 2 — score and polish.** Survivors were scored on humor,
   punchiness, authenticity, and originality, then tightened word by
   word so the punch word lands last. The winner beat a mailbox-dent
   line (bigger laugh, slightly writerly), a ladder-and-brother line
   (rich character, soft final word), and a roadside-assistance line
   (warm and blunt, familiar frame).

Craft choices in the final line: "Fine" is the reluctant-permission tell;
"Saturday" pins it to a real plan a dad would text about; "full, clean"
is the checklist rhythm; the quoted "so technically." implies a whole
history of kid explanations without spending a word on it; normal
capitalization instead of the ALL-CAPS costume; no signoff, so the punch
word keeps the last position.

## Running

```sh
python3 main.py                              # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py  # local check
```

`main.py` validates the competition gate (single line, 1–160 characters,
UTF-8, no leading/trailing whitespace) before writing, writes the line
with no trailing newline, then reads it back and verifies byte equality.
No network, no randomness: every run is byte-identical.

## License

MIT — see [LICENSE](LICENSE).
