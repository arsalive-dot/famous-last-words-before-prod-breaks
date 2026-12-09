# Famous Last Words Before Prod Breaks

[![Famous Last Words Before Prod Breaks](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/arsalive-dot/famous-last-words-before-prod-breaks/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/arsalive-dot/famous-last-words-before-prod-breaks/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=makefun)

A small program that writes one line — the thing an AI coding agent says
in the instant before it breaks production — to `/output/entry.txt`.

Entry for the [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
bounty on [make.fun](https://make.fun).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and writes the entry via a
temporary file plus `os.replace`, with mode `644`.
