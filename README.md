# tiny-holiday-20261214

[![make.fun bounty](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6?utm_source=github&utm_medium=readme&utm_campaign=tiny-holiday-20261214)
[![Rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/katsumitasachiko-afk/tiny-holiday-20261214/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6?utm_source=github&utm_medium=readme&utm_campaign=tiny-holiday-20261214&utm_content=rank)
[![Reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/katsumitasachiko-afk/tiny-holiday-20261214/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6?utm_source=github&utm_medium=readme&utm_campaign=tiny-holiday-20261214&utm_content=reward)

Sink Regatta Day turns a sink into a miniature racecourse, with a household chore as the unexpected prize: “Sink Regatta Day: Fold 2 paper boats and race them across the sink; the first to sink wins its captain the dishes.” Built for make.fun's **Name a Tiny Holiday for Today** competition; candidate research and selection are in [RESEARCH.md](RESEARCH.md).

## Run

Requires Python 3, standard library only. No network or dependencies.

```sh
python3 main.py
```

Writes `/output/entry.txt`, creating the directory if needed. To choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

## Artifact

```text
Sink Regatta Day: Fold 2 paper boats and race them across the sink; the first to sink wins its captain the dishes.
```

The entry text is exactly **114 characters**. The file contains **115 characters and 115 UTF-8 bytes**, including exactly one terminal LF and no BOM. Output is deterministic and fits the 140-character gate and the 105–137-character editorial target, with the newline included.

Licensed under [MIT](LICENSE).
