# -*- coding: utf-8 -*-
"""Numeric parity between the English and Chinese section files."""
import pathlib
import re
from collections import Counter

NUM = re.compile(r"\d+(?:\.\d+)?")


def nums(path):
    s = path.read_text(encoding="utf-8")
    out = []
    for ln in s.split("\n"):
        buf = []
        for i, ch in enumerate(ln):
            if ch == "%" and (i == 0 or ln[i - 1] != chr(92)):
                break
            buf.append(ch)
        out.append("".join(buf))
    return Counter(NUM.findall("\n".join(out)))


bad = 0
for en in sorted(pathlib.Path("sections").glob("*.tex")):
    zh = pathlib.Path("sections_zh") / en.name
    if not zh.exists():
        print("MISSING", zh.name)
        bad += 1
        continue
    a, b = nums(en), nums(zh)
    d1, d2 = a - b, b - a
    flag = "ok " if not d1 and not d2 else "DIFF"
    if flag == "DIFF":
        bad += 1
        print(f"{flag} {en.name:18s} only-EN={dict(list(d1.items())[:6])} only-ZH={dict(list(d2.items())[:6])}")
    else:
        print(f"{flag} {en.name:18s} tokens={sum(a.values())}")
print("files with differences:", bad)
