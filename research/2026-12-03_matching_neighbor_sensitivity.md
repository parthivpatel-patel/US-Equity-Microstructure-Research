# Exploratory matching sensitivity — 2026-12-03

Historical Phase 2 security panel SHA-256: 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Local fingerprint, not official authentication. Restrict to 23 pre and 19 post observation days: 68 provisional treated, 2162 controls. Matching with replacement, pooled sample standardization, Euclidean distance, pre-period hidden trade frequency, hidden share volume and log trade count. Equal treated weights. Results in percentage points:

| k | Unique controls | Frequency | Volume |
|---|---:|---:|---:|
|1|39|-1.066310|-0.520077|
|3|78|-1.173160|-0.658751|
|5|105|-0.958803|-0.393886|
|10|156|-1.043238|-0.324237|

Nearest distance median 0.163825, maximum 0.657790. The direction survives this exploratory neighbor-count grid, but magnitude and control reuse vary. Pooled standardized mean differences for k=3: 0.048291, 0.066252, 0.103846. Not causal; no uncertainty intervals; no calendar identity or treatment authentication established. Daily data needed for serial dependence and placebo tests.

Reproduction (Python, pandas, NumPy; supply historical CSV locally):
```python
import pandas as p, numpy as n
d=p.read_csv('roundlot_phase2_security_panel.csv')
d=d[(d.days_pre==23)&(d.days_post==19)].copy()
x=d[['r_pre','v_pre']].assign(logtr=n.log(d.trades_pre))
x=(x-x.mean())/x.std()
t=d.treated==1
a=x[t].values; b=x[~t].values
dist=((a[:,None,:]-b[None,:,:])**2).sum(2)**.5
for k in [1,3,5,10]:
    ix=dist.argsort(1)[:,:k]
    c=d[~t].iloc[ix.ravel()]
    print(k,c.Ticker.nunique(),100*(d[t][['dr','dv']].mean()-c[['dr','dv']].mean()),a.mean(0)-b[ix].mean((0,1)))
```
