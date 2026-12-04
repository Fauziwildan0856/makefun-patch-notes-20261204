# Planet Earth v2.0 Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Fauziwildan0856/makefun-patch-notes-20261204/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Fauziwildan0856/makefun-patch-notes-20261204/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [Planet Earth v2.0 Patch Notes](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) bounty on make.fun, by [Fauziwildan0856](https://github.com/Fauziwildan0856/makefun-patch-notes-20261204).

## The entry

> Fixed: rain now falls where farmers need it; known issue: it still falls hardest on freshly washed cars.

104 characters — one single line, inside the kit's 1–180 character gate.

The joke is a genuine changelog note in two clauses: the fix routes rain to the farmers who need it, and the known issue undercuts it — the rain still falls hardest on freshly washed cars. A concrete, true, mildly annoying fact of life, recast as a software bug and delivered with a straight engineer's face.

## How it works

`main.py` (Python standard library only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads it back and verifies it against the kit's gate: UTF-8 text, 1 to 180 characters, not only whitespace, and a single line. It exits 0 only when every check passes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/patch-notes-sim1 python3 main.py
cat /tmp/patch-notes-sim1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
