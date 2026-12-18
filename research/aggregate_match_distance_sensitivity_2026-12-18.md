# Exploratory matched-distance sensitivity (2026-12-18)

Input: roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. 2,262 securities, 68 provisionally treated. Globally optimal 1:1 matching without replacement, Euclidean distance on pooled standardized baseline hidden trade rate, hidden volume rate and log(1+trades). Filter the resulting pairs by distance (not reoptimization).

| Maximum distance | Pairs | Hidden trades pp | Hidden volume pp |
|---|---:|---:|---:|
| 0.25 | 37 | -0.418774 | 0.601748 |
| 0.50 | 59 | -1.180678 | -0.183511 |
| Unrestricted | 68 | -1.109265 | -0.222806 |

Median distance 0.238798; maximum 0.797463. Tightening the distance restriction reverses the volume contrast, but also changes the treated population. This is exploratory, not a causal estimate or a pretrend test. Aggregate data cannot establish common dates or serial dependence. Thresholds chosen post hoc; no confirmatory inference.

```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
d=pd.read_csv('roundlot_phase2_security_panel.csv')
z=d[['r_pre','v_pre']].assign(log=np.log1p(d.trades_pre))
z=(z-z.mean())/z.std()
a=d.treated==1
b=~a
dist=cdist(z[a],z[b])
i,j=linear_sum_assignment(dist)
delta=d.loc[a,['dr','dv']].to_numpy()[i]-d.loc[b,['dr','dv']].to_numpy()[j]
dd=dist[i,j]
for cap in [.25,.5,np.inf]:
    x=delta[dd<=cap]*100
    print(cap,len(x),x.mean(0))
```
