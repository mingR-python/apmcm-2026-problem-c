# -*- coding: utf-8 -*-
"""Conditional (fixed-effects) logistic regression for the matched pairs."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.discrete.conditional_models import ConditionalLogit

D = r"d:\02_开发\数模\_paper\repo\date\Data02_AfricanPenguins_playbacks_data.csv"
df = pd.read_csv(D)
df["responded"] = df["ResponseYesNo"].astype(int)
df["logD"] = np.log(df["Distance"])
df["is_call"] = (df["Type"] == "call").astype(int)

# stratum = experiment; the call/control indicator is the within-pair contrast
y = df["responded"].values
X = df[["is_call"]].astype(float).values
groups = df["expID"].values

m = ConditionalLogit(y, X, groups=groups).fit(disp=0)
names = ["is_call"]
print(m.summary().tables[1])
print("\nOR (is_call):", np.exp(m.params[1]), "| 95% CI",
      np.exp(m.conf_int()[1]))
