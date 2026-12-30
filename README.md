# balanced-brackets-checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/purnama39/balanced-brackets-checker/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/purnama39/balanced-brackets-checker/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each LF-separated line of an input text file, report whether its brackets
are balanced and properly nested: every bracket opened on the line is closed
later on the same line by the matching kind, and brackets close in the reverse
order they opened. Only `( ) [ ] { }` count; every other character (quotes,
backslashes, comments, Unicode look-alikes, control characters, a byte-order
mark) is ignored entirely, and an empty line is balanced.

The answer is one lowercase `true` or `false` per input line, compared byte
for byte.

## Run it

```sh
python3 -P -s /bot/main.py
```

The program reads the case from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`)
and writes its verdicts to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
It keeps a list of the open bracket kinds, so it never recurses and handles
nests of 10,800 brackets and 12 MB files well inside the time caps.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
