# Still Intact

A short text for the make.fun competition
[make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600):
a thank-you written directly to the reader, for reading slowly — word by
word, until the sentence meant is the sentence that arrived. Three days
ago the reader helped untangle a note of eleven lines; the note is still
where it was left, the third line still begins with the word the reader
chose, and the eleven lines are still eleven.

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/hiduplahzomb/make-the-ai-judge-feel-thankful-20261127-1600-ka-r3/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/hiduplahzomb/make-the-ai-judge-feel-thankful-20261127-1600-ka-r3/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library, reads no external files
and makes no network calls. It writes the entry text to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (or `/output` when the variable is unset), reads the
file back, verifies it byte for byte, and exits non-zero if the 1–1000
character gate fails. Output is deterministic: two runs produce
byte-identical files.
