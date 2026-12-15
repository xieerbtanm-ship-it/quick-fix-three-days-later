# Quick Fix, Three Days Later

[![Bounty](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![Rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/xieerbtanm-ship-it/quick-fix-three-days-later/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![Reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/xieerbtanm-ship-it/quick-fix-three-days-later/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

A one-line entry for the make.fun bounty
[Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3):
a status update on a twenty-minute fix that grew a handler, a schema,
and a whole service — while the button stayed broken.

## The entry

> Status: the Submit button doesn't submit. ETA 20 min. Found no handler, so I wrote one. Handler needed validation, which needed a schema. The schema is a service now. Button still doesn't submit.

195 characters, one line, safely under the 280-character limit.

## Run

```bash
python3 main.py
```

This writes the entry line to `/output/entry.txt` (creating `/output`
if needed) and prints it to stdout. Before writing, the script checks
that the entry is a single line under 280 characters. Python 3
standard library only; no dependencies to install.

## License

MIT — see [LICENSE](LICENSE).
