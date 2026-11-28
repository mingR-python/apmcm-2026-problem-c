# -*- coding: utf-8 -*-
"""A.5 becomes a code-availability statement instead of a listing."""
import pathlib

P = pathlib.Path(r"d:\02_开发\数模\_paper\paper")
BLOCK = r"""\subsection*{A.5 Software and source code}

Software: Python 3.14 with numpy 2.5, pandas 3.0, matplotlib 3.11 and statsmodels 0.15;
XeLaTeX for typesetting.

The complete source code is provided in the supplementary archive submitted with this paper
(\texttt{Capmcm26XXXXXXfj.zip}), as required by the submission specification. It consists of
three files, listed here with their size and the results they produce.

\begin{table}[htbp]
  \centering
  \caption{Source files in the supplementary archive.}\label{tab:code}
  \small
  \begin{tabular}{llrl}
    \toprule
    File & Produces & Lines & Random seed \\
    \midrule
    \texttt{q1\_q2.py} & Problem 1 and Problem 2 results, Figures 1--2 & 473 & 2026 \\
    \texttt{generate.py} & Problem 3 and Problem 4 results, Tables 8--22 & 391 & fixed \\
    \texttt{make\_figs.py} & Figures 1--8 & 232 & fixed \\
    \bottomrule
  \end{tabular}
\end{table}

The scripts read only the data files distributed with the problem and write plain CSV tables, so
every number in this paper can be regenerated without any private dependency. The code is not
reproduced in the appendix because its string literals contain the Chinese names of the output
tables, which would violate the English-only requirement for the paper.
"""

p = P / "sections/appendix.tex"
s = p.read_text(encoding="utf-8")
i = s.find(r"\subsection*{A.5 Source code}")
if i > 0:
    p.write_text(s[:i] + BLOCK, encoding="utf-8")
    print("A.5 replaced with availability statement")
else:
    print("A.5 not found")
