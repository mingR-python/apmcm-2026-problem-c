# -*- coding: utf-8 -*-
"""Double any lone trailing backslash on lines that look like table rows."""
import pathlib
import sys

BS = chr(92)
for name in sys.argv[1:]:
    p = pathlib.Path(name)
    lines = p.read_text(encoding="utf-8").split("\n")
    changed = 0
    out = []
    for ln in lines:
        s = ln.rstrip()
        if s.endswith(BS) and "&" in s:
            n = len(s) - len(s.rstrip(BS))
            if n % 2 == 1:
                ln = s + BS
                changed += 1
        out.append(ln)
    p.write_text("\n".join(out), encoding="utf-8")
    print(name, "fixed lines:", changed)
