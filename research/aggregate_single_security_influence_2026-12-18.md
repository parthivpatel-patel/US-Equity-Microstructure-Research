# Single-security deletion sensitivity (exploratory)

Input: recovered roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. 68 provisional treated and 2,194 comparison securities. Not authenticated raw SEC data.

Outcome | Full contrast (pp) | Minimum leave-one-out | Maximum leave-one-out
---|---:|---:|---:
Hidden trades | -3.462929 | -3.624902 | -3.287581
Hidden volume | -2.572053 | -2.708470 | -2.434679

All 2,262 single-security deletions preserve the negative unmatched contrast for each outcome. This rules out a single observation driving the sign in this specific equal-weight specification, not joint influence, confounding, treatment misclassification or serial dependence. The deletion range is not a confidence interval. The aggregate sample differs from the historical matched exchange panel.

Reproduction (Python):
```python
import pandas as pd
import numpy as np
p = pd.read_csv("roundlot_phase2_security_panel.csv")
for y in ["dr", "dv"]:
    a = p.loc[p.treated == 1, y].to_numpy()
    b = p.loc[p.treated == 0, y].to_numpy()
    d = a.mean() - b.mean()
    loo = np.r_[(a.sum()-a)/(len(a)-1)-b.mean(),
                a.mean()-(b.sum()-b)/(len(b)-1)]
    print(y, d*100, loo.min()*100, loo.max()*100)
```
