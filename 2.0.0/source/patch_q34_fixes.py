# -*- coding: utf-8 -*-
"""Apply the reviewed corrections to Q3/Q4 (allowed files only)."""
import pathlib

BS = chr(92)


def edit(path, pairs, tag=""):
    p = pathlib.Path(path)
    s = p.read_text(encoding="utf-8")
    ok = 0
    for a, b in pairs:
        if a not in s:
            print("  MISS", tag, "|", a[:60].replace("\n", " "))
            continue
        s = s.replace(a, b, 1)
        ok += 1
    p.write_text(s, encoding="utf-8")
    print(f"{path}: {ok}/{len(pairs)} applied")


# ---------------------------------------------------------------- Q4
q4 = [
# 1) the index is driven by fidelity, not by both factors declining
(r"""will not recruit, regardless of audibility. The cost of this choice is that $F$ and $P$ are
correlated (both decline with distance), so the index should be read as a structural
decomposition, not as a causal product.""",
 r"""will not recruit, regardless of audibility. The cost of this choice is that $F$ and $P$ are
positively correlated, so the index should be read as a structural decomposition rather than as
a causal product. The data also show that the two factors are not equally distance-dependent:
fidelity falls steeply beyond 64 m, whereas the recruitment probability declines only weakly
with distance (OR 0.87 per $e$-fold, 95\% CI 0.53--1.44, $p=0.59$). The radius is therefore
driven mainly by the physics of the signal, and the behavioural term acts as a near-constant
scaling of it."""),
# 2) PCA numbers replaced by the reproducible ones
(r"""principal component of the three correlations explains 73.5--85.2\% of their variance, with
loadings of approximately 0.35, 0.35 and 0.30; this is the alternative we report alongside the
equal-weight scheme.""",
 r"""principal component of the three correlations explains most of their variance in our
recomputation (91.0\% for flat, 94.9\% for modulated and 95.4\% for two-voice at trial level),
with normalised weights of about 0.37, 0.35 and 0.29. This is the alternative we report alongside
the equal-weight scheme.""") ,
# 3) scenario list corrected (there is no separate recruitment-penalty row)
(r"""Table~\ref{tab:q4-scen} and Figure~\ref{fig:q4-scen} report seven scenarios. Two are taken
directly from the problem's examples (threshold 0.5 to 0.6 and 0.7; correlations reduced by 5 to
20 percentage points); the others represent a 3 dB noise increase, a deterioration of sea state
and a pure recruitment penalty.""",
 r"""Table~\ref{tab:q4-scen} and Figure~\ref{fig:q4-scen} report a baseline plus six
perturbations: two thresholds taken from the problem's examples (0.5 to 0.6 and 0.7), two
reductions in all three correlations (5 and 20 percentage points), a 3 dB noise increase, and one
impairment of recruitment (implemented as a deterioration of sea state)."""),
# 4) ranking statement: the exception is not among the seven
(r"""of call types is stable across all seven scenarios --- two-voice remains first and flat last ---
with one important exception discussed below. Third, the noise scenario and the threshold 0.6
scenario produce identical radii, because both were implemented as a shift of $-0.10$ in
fidelity; this is a limitation of the scenario design and not a coincidence in the data. A finer
noise model would require an explicit signal-to-noise calculation that the supplied data do not
support.""",
 r"""of call types is stable across the seven rows --- two-voice remains first and flat last.
The exception to this stability does not appear in the table: it appears in the weight
sensitivity of Section~\ref{sec:q2-sens}, where an envelope-heavy weighting reverses the order.
Third, two pairs of rows are numerically identical by construction. Threshold 0.6 and the 3 dB
noise scenario coincide because both were implemented as a shift of $-0.10$ in fidelity, and the
$-20$ percentage-point correlation reduction coincides with the sea-state scenario because both
were implemented as a multiplication of the index by 0.8. These are limitations of a
one-dimensional scenario design, not coincidences in the data; a finer noise model would require
an explicit signal-to-noise calculation that the supplied data do not support."""),
# 5) buffer covers the empirical estimate -> approximately
(r"""under a logistic fit. A 200 m buffer covers the empirical estimate; a precautionary""",
 r"""under a logistic fit. A 200 m buffer approximately covers the empirical estimate (203 m); a precautionary"""),
# 6) noise equivalence wording
(r"""radius to 102--171 m (Table~\ref{tab:q4-scen}).""",
 r"""radius to 102--171 m (Table~\ref{tab:q4-scen}), if a 3 dB increase were equivalent to the
        assumed 0.10 drop in fidelity used to build that scenario."""),
]
edit("sections/q4.tex", q4, "q4")

# ---------------------------------------------------------------- Q4: kappa fixed, P_recruit vs P(any)
q4b = [
(r"""  \item \textbf{Behaviour-limited (primary).} $\kappa = 0.5\,\mathrm{CEI}(50\,\mathrm{m})$, that is,""",
 r"""  \item \textbf{Behaviour-limited (primary).} $\kappa = 0.5\,\mathrm{CEI}(50\,\mathrm{m})$, held
        fixed at its baseline value in every scenario, that is,"""),
]
edit("sections/q4.tex", q4b, "q4-kappa")

q4c = [
(r"""where $\rho$ is the fraction of individuals in a responding group that actually participate.""",
 r"""where $\rho$ is the fraction of individuals in a responding group that actually participate.
The probability in Equation~\eqref{eq:expected} is the probability of \emph{any} response, not
$P_{\mathrm{recruit}}$: the two outputs answer different questions. The index asks how strong the
communication channel is and uses the narrower recruitment event (approach or vocalisation),
whereas the expected-responder count asks how many birds arrive and therefore keeps the broader
any-response event."""),
]
edit("sections/q4.tex", q4c, "q4-expected")

# ---------------------------------------------------------------- citations
intro = [
(r"""A conservation programme that wishes to reduce acoustic disturbance therefore needs three
quantities that connect to one another:""",
 r"""A conservation programme that wishes to reduce acoustic disturbance therefore needs three
quantities that connect to one another \cite{ref1,ref2,ref3}:"""),
]
edit("sections/intro.tex", intro, "intro-cite")

q3 = [
(r"""Because the design is paired, the correct test compares the discordant pairs.""",
 r"""Because the design is paired, the correct test compares the discordant pairs \cite{ref5}."""),
(r"""We fit a generalised estimating equation with a logit link, an exchangeable working
correlation within experiment, and the four factors as additive terms:""",
 r"""We fit a generalised estimating equation \cite{ref4} with a logit link, an exchangeable working
correlation within experiment, and the four factors as additive terms:"""),
(r"""A Stuart--Maxwell test on the $8\times8$
paired table gives""",
 r"""A Stuart--Maxwell test \cite{ref6} on the $8\times8$
paired table gives"""),
(r"""The \emph{unconditional} restricted mean survival time
$\mathrm{RMST}(60)=\int_0^{60}S(t)\,dt$ keeps the non-responders in the denominator""",
 r"""The \emph{unconditional} restricted mean survival time
$\mathrm{RMST}(60)=\int_0^{60}S(t)\,dt$ \cite{ref8} keeps the non-responders in the denominator"""),
]
edit("sections/q3.tex", q3, "q3-cite")

q4d = [
(r"""computed by
interpolation and reported with a bootstrap interval over the available records.""",
 r"""computed by
interpolation and reported with a bootstrap interval over the available records \cite{ref7}."""),
]
edit("sections/q4.tex", q4d, "q4-cite")
