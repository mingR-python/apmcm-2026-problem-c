# -*- coding: utf-8 -*-
"""Round-2 corrections: respond to 2hao's Q3-Q8."""
import pathlib

BS = chr(92)


def edit(path, pairs, tag=""):
    p = pathlib.Path(path)
    s = p.read_text(encoding="utf-8")
    ok = 0
    for a, b in pairs:
        if a not in s:
            print("  MISS", tag, "|", a[:70].replace("\n", " "))
            continue
        s = s.replace(a, b, 1)
        ok += 1
    p.write_text(s, encoding="utf-8")
    print(f"{path}: {ok}/{len(pairs)}")


# ---- Q3: remove the PCA percentages that clash with the frozen Q2
edit("sections/q4.tex", [(
r"""principal component of the three correlations explains most of their variance in our
recomputation (91.0\% for flat, 94.9\% for modulated and 95.4\% for two-voice at trial level),
with normalised weights of about 0.37, 0.35 and 0.29. This is the alternative we report alongside
the equal-weight scheme.""",
r"""principal component of the three correlations gives normalised weights close to equal (about
0.37, 0.35 and 0.29 in our recomputation), so an equal-weight and a principal-component composite
produce similar fidelity curves. We keep equal weights as the baseline because they require fewer
assumptions, and report the principal-component alternative in the sensitivity analysis.""")], "q4-pca")

# ---- Q4: data.tex labels and the block-bootstrap contradiction
edit("sections/data.tex", [(
r"""    Scenario & Definition & Vocal events & Any response & Control responses \\""",
r"""    Scenario & Definition & Vocal events & Any response (278 rows) & of which control \\""")], "data-tab2")

edit("sections/data.tex", [(
r"""too narrow by a factor of about 2.5. All uncertainty statements about $F(d)$ in this paper
therefore use a \emph{block} bootstrap that resamples the 30 blocks, not the rows.""",
r"""too narrow by a factor of about 2.5. All uncertainty statements about the CEI radii in
Section~\ref{sec:q4} therefore use a \emph{block} bootstrap that resamples the 30 blocks, not the
rows \cite{ref7}. The threshold radii of Problem~2 (Table~\ref{tab:q2-ranges}) come from the
source analysis, which resamples individual records; those intervals should be read as lower
bounds, and the model-family range is the honest summary.""")], "data-bootstrap")

# ---- Q5: make the 108 explicit
edit("sections/q3.tex", [(
r"""Of the 108 responding trials, nine have a latency of zero;""",
r"""Of the 108 responding trials (90 call, 18 control), nine have a latency of zero;""")], "q3-108")

# ---- Q6: figure 8 caption
edit("sections/q4.tex", [(
r"""  \caption{Communication effectiveness index against distance, with block-bootstrap 95\%
  bands. The index is not monotone below 16 m because both fidelity and recruitment are
  estimated with noise there.}\label{fig:q4-cei}""",
r"""  \caption{Communication effectiveness index against distance. The bands reflect fidelity
  sampling only (block bootstrap over the 30 blocks); the recruitment term is held at its point
  estimate. The index is not monotone over 4--64 m because the fidelity curves themselves are
  not.}\label{fig:q4-cei}""")], "q4-fig8")

# ---- Q8: appendix tables
APP = r"""

\subsection*{A.3 Date-adjusted sensitivity for the call-type effect}

Date is strongly associated with call type (Cram\'er's $V=0.528$), so the call-type odds ratios
could in principle be an artefact of when each call type was played. Table~\ref{tab:date-adj}
refits the model of Equation~\eqref{eq:gee} with a fixed effect for each recording date
(12 levels, 19 parameters, 139 clusters).

\begin{table}[htbp]
  \centering
  \caption{Call-type odds ratios before and after adjusting for recording date.}\label{tab:date-adj}
  \small
  \begin{tabular}{lrrrr}
    \toprule
    & \multicolumn{2}{c}{Unadjusted} & \multicolumn{2}{c}{Date-adjusted} \\
    \cmidrule(lr){2-3}\cmidrule(lr){4-5}
    Call type & OR [95\% CI] & $p$ & OR [95\% CI] & $p$ \\
    \midrule
    flat & 13.75 [6.58, 28.73] & $<0.001$ & 15.79 [6.44, 38.73] & $<0.001$ \\
    mod & 16.28 [6.39, 41.47] & $<0.001$ & 45.98 [13.13, 161.07] & $<0.001$ \\
    tv & 22.38 [9.47, 52.89] & $<0.001$ & 38.73 [12.90, 116.26] & $<0.001$ \\
    \bottomrule
  \end{tabular}
\end{table}

Adjustment increases the modulated and two-voice odds ratios by a factor of two to three and
widens their intervals substantially, but every effect remains significant. The date-confound
therefore inflates our uncertainty rather than explaining the effect away.

\subsection*{A.4 The recruitment model behind the index}

The index of Equation~\eqref{eq:cei} uses a second response definition, recruitment
(approach or vocalisation), fitted with the same estimating equations. Table~\ref{tab:gee-recruit}
reports it. Its most important entry is the distance term.

\begin{table}[htbp]
  \centering
  \caption{GEE for recruitment (approach or vocalisation). n = 278, 139 clusters.}\label{tab:gee-recruit}
  \small
  \begin{tabular}{lrrr}
    \toprule
    Term & OR & 95\% CI & $p$ \\
    \midrule
    flat vs control & 54.66 & 16.32--183.07 & $<0.001$ \\
    mod vs control & 42.59 & 13.08--138.63 & $<0.001$ \\
    tv vs control & 68.04 & 20.46--226.23 & $<0.001$ \\
    $\log$ distance (per $e$-fold) & 0.873 & 0.529--1.439 & 0.593 \\
    Group size (per bird) & 0.944 & 0.898--0.992 & 0.023 \\
    Context: commuting vs after & 0.794 & 0.340--1.857 & 0.595 \\
    Context: searching vs after & 2.677 & 0.891--8.044 & 0.079 \\
    \bottomrule
  \end{tabular}
\end{table}

Recruitment declines only weakly with distance and not significantly ($p=0.59$), whereas the
any-response outcome of Table~\ref{tab:q3-gee} declines clearly ($p=0.008$). The difference is
informative: distance mainly suppresses the cheap responses (heads-up, vocalisation) rather than
the decision to approach. It also means that the distance profile of the index is driven by
fidelity rather than by behaviour.
"""
p = pathlib.Path("sections/appendix.tex")
s = p.read_text(encoding="utf-8")
if "A.3 Date-adjusted" not in s:
    p.write_text(s.rstrip() + "\n" + APP, encoding="utf-8")
    print("appendix: A.3 + A.4 added")
else:
    print("appendix: already has A.3")
