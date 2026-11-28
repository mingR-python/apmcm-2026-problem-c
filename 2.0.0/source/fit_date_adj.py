# -*- coding: utf-8 -*-
"""Fit the date-adjusted GEE for the Q3 sensitivity appendix."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

D = r"d:\02_开发\数模\_paper\repo\date\Data02_AfricanPenguins_playbacks_data.csv"
df = pd.read_csv(D)
df["responded"] = df["ResponseYesNo"].astype(int)
df["logD"] = np.log(df["Distance"])
df["CallType"] = pd.Categorical(df["CallType"], ["control", "flat", "mod", "tv"])
df["Context"] = pd.Categorical(df["Context"], ["after", "commuting", "searching"])
df["Date"] = df["Date"].astype(str)

base = smf.gee("responded ~ C(CallType) + logD + Npenguins + C(Context)", groups="expID",
               data=df, family=sm.families.Binomial(),
               cov_struct=sm.cov_struct.Exchangeable()).fit()

adj = smf.gee("responded ~ C(CallType) + logD + Npenguins + C(Context) + C(Date)", groups="expID",
              data=df, family=sm.families.Binomial(),
              cov_struct=sm.cov_struct.Exchangeable()).fit()

rows = []
for term, label in [("C(CallType)[T.flat]", "flat"), ("C(CallType)[T.mod]", "mod"),
                    ("C(CallType)[T.tv]", "tv")]:
    ci_b, ci_a = base.conf_int().loc[term], adj.conf_int().loc[term]
    rows.append([label,
                 np.exp(base.params[term]), np.exp(ci_b[0]), np.exp(ci_b[1]), base.pvalues[term],
                 np.exp(adj.params[term]), np.exp(ci_a[0]), np.exp(ci_a[1]), adj.pvalues[term]])
out = pd.DataFrame(rows, columns=["call_type", "OR_base", "lo_base", "hi_base", "p_base",
                                  "OR_date", "lo_date", "hi_date", "p_date"])
pd.set_option("display.width", 160)
print(out.round(3).to_string(index=False))
print("\nrows:", len(df), "clusters:", df.expID.nunique(),
      "date levels:", df.Date.nunique(), "params:", len(adj.params))
out.to_csv(r"d:\02_开发\数模\_paper\paper\date_adjusted.csv", index=False, encoding="utf-8-sig")
