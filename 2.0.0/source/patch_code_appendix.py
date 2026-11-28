# -*- coding: utf-8 -*-
"""Copy the three scripts into the project and append them as an appendix listing."""
import pathlib
import shutil

P = pathlib.Path(r"d:\02_开发\数模\_paper\paper")
CODE = P / "code"
CODE.mkdir(exist_ok=True)

srcs = {
    "q1_q2.py": pathlib.Path(r"d:\02_开发\数模\_paper\repo\analysis\q1_q2.py"),
    "generate.py": pathlib.Path(r"d:\02_开发\数模\输出\07_Q3Q4_修正版\generate.py"),
    "make_figs.py": pathlib.Path(r"d:\02_开发\数模\_paper\paper\make_figs.py"),
}
for name, src in srcs.items():
    shutil.copyfile(src, CODE / name)
    print("copied", name, (CODE / name).stat().st_size, "bytes")

BLOCK = r"""

\subsection*{A.5 Source code}

Software: Python 3.14 with numpy 2.5, pandas 3.0, matplotlib 3.11 and statsmodels 0.15;
XeLaTeX for typesetting. The three scripts below reproduce every number and figure in this
paper from the files distributed with the problem. They are listed unmodified.

\lstset{
  basicstyle=\ttfamily\scriptsize,
  breaklines=true,
  columns=fullflexible,
  keepspaces=true,
  frame=single,
  framerule=0.3pt,
  numbers=left,
  numberstyle=\tiny\color{gray},
  numbersep=6pt,
  showstringspaces=false,
  extendedchars=true,
  inputencoding=utf8,
  literate={—}{{---}}1 {–}{{--}}1 {×}{{$\times$}}1 {≈}{{$\approx$}}1,
}

\subsubsection*{A.5.1 \texttt{q1\_q2.py} --- Problems 1 and 2}
\lstinputlisting[language=Python]{code/q1_q2.py}

\subsubsection*{A.5.2 \texttt{generate.py} --- Problems 3 and 4}
\lstinputlisting[language=Python]{code/generate.py}

\subsubsection*{A.5.3 \texttt{make\_figs.py} --- all figures}
\lstinputlisting[language=Python]{code/make_figs.py}
"""

p = P / "sections/appendix.tex"
s = p.read_text(encoding="utf-8")
if "A.5 Source code" not in s:
    p.write_text(s.rstrip() + BLOCK, encoding="utf-8")
    print("appendix: A.5 added")
else:
    print("appendix: already has A.5")
