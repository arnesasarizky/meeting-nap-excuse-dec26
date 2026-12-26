# Meeting Nap Excuse

[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220) [![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/arnesasarizky/meeting-nap-excuse-dec26/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220) [![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/arnesasarizky/meeting-nap-excuse-dec26/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

A one-line excuse for waking up after dozing off in a meeting: the
smartwatch has already logged the nap, congratulated its owner, and
left a keyboard print on one cheek as evidence.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

The program is deterministic, uses only the Python standard library,
and writes a single line of at most 160 characters to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
