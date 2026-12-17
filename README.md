# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rieztu/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rieztu/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` is a dependency-free Python 3 program. It reads a CSV file
from stdin and writes the deduplicated CSV to stdout: the header is
printed once, unchanged; exact duplicate data rows are removed,
keeping the first occurrence in original order; rows are compared as
whole lines; a single trailing empty line is ignored; and every
output line ends in a newline.

Implementation: one buffered read, one `split`, a `set` of seen rows
(size-growth check, so one hash lookup per row), and one joined
write. Rows stay opaque bytes — no decoding and no CSV parsing — so
kept rows are byte-for-byte identical to the input.

## Run

```sh
printf 'id,name\n1,Ada\n2,Bob\n1,Ada\n' | python3 main.py
```

Output:

```text
id,name
1,Ada
2,Bob
```

## License

MIT — see [LICENSE](LICENSE).
