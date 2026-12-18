# Exploratory aggregate optimal matching — 2026-12-17
Historical panel SHA-256: 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. 68 provisional treated, 2194 comparisons. Not authenticated against original SEC ZIPs.
Global minimum total Euclidean distance matching without replacement, using pooled-standardized baseline hidden trade rate, hidden volume rate and log(1+pre trades). One or three controls per treated.
| Controls per treated | Trade contrast pp | Volume contrast pp | Residual standardized mean gaps (three covariates) |
|---|---:|---:|---|
|1|-1.109265|-0.222806|0.076731, 0.088943, 0.164737|
|3|-2.199732|-1.228872|0.193084, 0.307340, 0.400698|
Before matching gaps: 1.475371, 1.936560, 1.087827. Maximum pair distances 0.797639 and 1.564618 respectively.
```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
p=pd.read_csv('roundlot_phase2_security_panel.csv')
X=np.column_stack([p.r_pre,p.v_pre,np.log1p(p.trades_pre)])
X=(X-X.mean(0))/X.std(0)
t=p.treated.eq(1).values
a,b=X[t],X[~t]
d=((a[:,None,:]-b[None,:,:])**2).sum(2)**.5
for k in [1,3]:
    i,j=linear_sum_assignment(np.repeat(d,k,axis=0))
    c=p[~t].iloc[j]
    print(k,len(c),100*(p[t][['dr','dv']].mean()-c[['dr','dv']].mean()))
    print(a.mean(0)-b[j].mean(0),d[i//k,j].max())
```
Manuscript interpretation: improved baseline balance coincides with attenuation of both descriptive contrasts; the three-control specification sacrifices balance for breadth. This is not a reconstruction of the original 204 matched controls, does not establish parallel trends, and lacks daily or exchange identifiers for dependence-aware inference. No causal claims or p-values. Related DERA working paper (August 12 2026): https://www.sec.gov/files/dera-srk-mkt-red-rnd-lot-2610.pdf uses order-book data and a threshold design for distinct liquidity outcomes; our aggregate hidden-execution contrasts do not replicate that design.
