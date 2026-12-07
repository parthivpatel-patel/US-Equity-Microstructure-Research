# Exploratory aggregate-panel matching sensitivity

Input: roundlot_phase2_security_panel.csv, 345329 bytes, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Historical derived panel, not independently authenticated SEC source. Restrict to 23 pre and 19 post observations (counts do not prove calendar alignment). 68 provisionally treated and 2162 controls. 

Optimal one-to-one matching without replacement on Euclidean distance of pooled-standardized pre-period trade-count share, volume share and log(1+pre trades). Standardized mean differences before matching: 1.4913, 1.9511, 1.0983; after: 0.0773, 0.0895, 0.1715. Residual activity imbalance remains.

| Maximum assigned distance | Pairs | Trade-count change contrast (pp) | Volume change contrast (pp) |
|---|---:|---:|---:|
| unrestricted | 68 | -1.1093 | -0.2228 |
| 0.25 | 35 | -0.8277 | +0.0795 |
| 0.50 | 59 | -1.1807 | -0.1835 |
| 1.00 | 68 | -1.1093 | -0.2228 |

Calipers filter the original optimal assignment rather than reoptimizing. Exploratory choices, not preregistered. Matching substantially attenuates descriptive differences; volume changes sign under strict filtering. No causal or inferential claim. Exchange matching, daily pretrends, placebo, serial dependence and treatment authentication require additional inputs.

## Reproduction
```python
import pandas as pd
import numpy as np
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment
d = pd.read_csv("roundlot_phase2_security_panel.csv")
d = d[(d.days_pre == 23) & (d.days_post == 19)].copy()
x = np.column_stack([d.r_pre, d.v_pre, np.log1p(d.trades_pre)])
x = (x-x.mean(0))/x.std(0)
t = d.treated == 1
a,b = d[t],d[~t]
dist = cdist(x[t],x[~t])
i,j = linear_sum_assignment(dist)
z = a.iloc[i][["dr","dv"]].to_numpy()-b.iloc[j][["dr","dv"]].to_numpy()
print(x[t].mean(0)-x[~t].mean(0))
print(x[t][i].mean(0)-x[~t][j].mean(0))
for c in [np.inf,.25,.5,1]:
    k = dist[i,j]<=c
    print(c,k.sum(),100*z[k].mean(0))
```
