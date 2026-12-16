# Exploratory matched-pair weighting sensitivity — 2026-12-16

Input: recovered roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Same 68 globally assigned pairs as the preceding distance-trimming analysis. Both members of each pair receive the same weight, determined exclusively by treated pre-period trade count.

| Pair weighting | Hidden trade contrast (pp) | Hidden volume contrast (pp) |
|---|---:|---:|
| Equal | -1.109265 | -0.222806 |
| Treated pre trades | -1.538840 | -0.455992 |
| Square root of treated pre trades | -1.402743 | -0.641954 |
| Treated pre trades capped at 90th percentile | -1.681075 | -1.239572 |

Uncapped trade weights have Kish effective sample size 10.3964 of 68 pairs; the five largest weights account for 54.6747% of total weight. This is a concentration diagnostic, not an inferential degrees-of-freedom estimate.

Manuscript interpretation: even holding matched identities fixed, changing the target weighting materially changes the descriptive contrast. The volume contrast is particularly sensitive. These exploratory weights are not preregistered; capping does not necessarily move estimates toward the equal-weight result. No causal interpretation or serial-dependence inference is warranted. Daily observations, authenticated treatment and original archive bytes remain unavailable.

Reproduction:
```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
d = pd.read_csv("roundlot_phase2_security_panel.csv")
d = d[(d.days_pre == 23) & (d.days_post == 19)].copy()
d["log"] = np.log(d.trades_pre)
t, c = d[d.treated == 1], d[d.treated == 0]
cols = ["r_pre", "v_pre", "log"]
z = (d[cols] - d[cols].mean()) / d[cols].std()
a,b = linear_sum_assignment(cdist(z.loc[t.index],z.loc[c.index]))
p,q = t.iloc[a],c.iloc[b]
delta = p[["dr","dv"]].to_numpy()-q[["dr","dv"]].to_numpy()
w = p.trades_pre.to_numpy()
for weights in [np.ones(len(w)),w,np.sqrt(w),np.minimum(w,np.quantile(w,.9))]:
    print(100*np.average(delta,axis=0,weights=weights))
print(w.sum()**2/(w@w),np.sort(w)[-5:].sum()/w.sum())
```

Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange
