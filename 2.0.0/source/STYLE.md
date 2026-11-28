# Paper style contract (APMCM 2026, Problem C)

Every `.tex` fragment in `sections/` must follow these rules. The fragment is `\input{}`-ed
directly into `main.tex`, so it must NOT contain `\documentclass`, `\begin{document}`, or a preamble.

## Hard rules

1. **All English.** No CJK characters anywhere in the body, captions, tables or labels.
2. **No new packages.** The preamble in `main.tex` already loads: amsmath, amssymb, bm,
   graphicx, booktabs, longtable, tabularx, multirow, array, caption, enumitem, xcolor,
   listings, url, hyperref (loaded last). Use only these.
3. **No custom macros.** The preamble defines only `\R`, `\E`, `\Prob`.
4. **Sectioning**: start at `\section{...}`. Never emit `\section*`.
5. **Labels** must be prefixed by question: `tab:q3-pair`, `fig:q3-forest`, `sec:q3-latency`.
6. **Numbers**: one decimal for OR/CI below 100, two significant digits for p-values.
   Write `$p<0.001$` instead of `$p=3.2\times10^{-12}$` unless the exact value matters.
   Percentages: `64.8\%` (escaped).
7. **Cross-references**: use `Table~\ref{}` / `Figure~\ref{}`; never hard-code "Table 3".
8. **Every table/figure must be referenced in the text before or immediately after it.**

## Table template

```latex
\begin{table}[htbp]
  \centering
  \caption{Paired McNemar tests for the four response outcomes.}\label{tab:q3-pair}
  \small
  \begin{tabular}{lrrrrr}
    \toprule
    Outcome & $b$ & $c$ & OR & 95\% CI & $p$ \\
    \midrule
    Any response & 74 & 2 & 37.0 & 9.9--311 & $<0.001$ \\
    \bottomrule
  \end{tabular}
\end{table}
```

Use `booktabs` rules only (`\toprule/\midrule/\bottomrule`), never `\hline`.
Column spec: `l` for labels, `r` or `c` for numbers. No vertical rules.

## Figure template

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.48\textwidth]{figs/fig5_forest.png}
  \caption{Adjusted odds ratios from the GEE model. Filled markers: $p<0.05$.}\label{fig:q3-forest}
\end{figure}
```

Available figures (do not invent others):

| file | content |
|---|---|
| `figs/fig1_features.png` | Q1 boxplots: Duration, F01, Fpeak, Q50 by call type |
| `figs/fig2_fidelity.png` | Q2 composite fidelity $F(d)$ vs distance with thresholds |
| `figs/fig3_rates.png` | Q3 response rates by behaviour, call vs control, Wilson CI |
| `figs/fig4_combos.png` | Q3 eight response-combination shares |
| `figs/fig5_forest.png` | Q3 GEE odds ratios (forest) |
| `figs/fig6_km.png` | Q3 Kaplan--Meier curves of time to first response |
| `figs/fig7_cei.png` | Q4 CEI curves with block-bootstrap bands |
| `figs/fig8_scenarios.png` | Q4 radii under seven scenarios |

## Math style

- Inline: `$F(d)$`, `$P_{\mathrm{recruit}}$`
- Display: `\begin{equation} ... \label{eq:cei} \end{equation}`
- Use `\mathrm{}` for multi-letter subscripts (`P_{\mathrm{recruit}}`, `F_{\mathrm{spec}}`).

## Length budget

| fragment | target |
|---|---|
| `sections/q1.tex` | 2.5 pages |
| `sections/q2.tex` | 3 pages |
| `sections/q3.tex` | 5 pages |
| `sections/q4.tex` | 4 pages |

## Honesty rules (they are scored)

- Observational language: "associated with", never "causes".
- Always report uncertainty: CI or bootstrap range.
- State when a conclusion is model- or threshold-dependent.
- Do not claim "no effect" from a non-significant test; write "not detected".
