# Fastest CSV Dedupe Sprint in Node

![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shubings/makefun-csv-dedupe-20261217/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shubings/makefun-csv-dedupe-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A deterministic program that writes a short Node program (main.mjs) deduplicating CSV rows in one Set-backed pass, header once, first occurrence kept.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`, falling back to `./entry.txt`. The entry itself is the Node program: save it as `main.mjs` and run `node main.mjs` to dedupe every `/input/<id>.in` into `/output/<id>.out`, or `node main.mjs <id>` for a single file.
