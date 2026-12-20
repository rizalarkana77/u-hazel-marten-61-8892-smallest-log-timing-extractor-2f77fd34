# Smallest Log Timing Extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/rizalarkana77/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/rizalarkana77/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

A make.fun bounty entry: a 144-byte Python 3 program that reads log
lines from stdin and prints the total of every `took=<value>ms` timing.

```sh
printf 'INFO took=120ms\nWARN took=45.5 ms\n' | python3 main.py
# 165.5
```

Lines without `took=` add nothing. Multiple timings on one line all
count, and negative and decimal values are summed exactly with
`Decimal` (no float rounding), printing `0` when there are none.

## License

MIT — see [LICENSE](LICENSE).
