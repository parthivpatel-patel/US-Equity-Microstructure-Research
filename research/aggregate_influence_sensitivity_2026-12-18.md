# Exploratory aggregate influence sensitivity — 2026-12-18

Recovered historical roundlot_phase2_security_panel.csv (345329 bytes; SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb), 2262 securities, 68 provisionally treated, 2194 controls. Original SEC archive provenance and treatment assignments remain unverified.

All contrasts in percentage points; equal security weights, full unmatched comparison group.

| Outcome | Full | Leave-one-treated-out minimum | Maximum | Pooled 1% winsorization | Pooled 5% winsorization |
|---|---:|---:|---:|---:|---:|
| Hidden trades | -3.462929 | -3.624902 | -3.287581 | -3.482124 | -3.365540 |
| Hidden volume | -2.572053 | -2.708470 | -2.434679 | -2.610662 | -2.595600 |

## Manuscript interpretation
Neither deletion of any single provisionally treated security nor pooled tail clipping reverses the unmatched descriptive contrasts. This narrows the explanation for the previously observed specification sensitivity: isolated treated outliers are not sufficient to explain the negative unmatched estimates. It does not rule out confounding, collective influence, treatment misclassification or temporal dependence. Tail thresholds were selected exploratorily; clipping changes the estimand. No causal inference or confidence interval is claimed.

## Reproduction
```python
import pandas as pd
import numpy as np
p = pd.read_csv("roundlot_phase2_security_panel.csv")
for y in ["dr", "dv"]:
    a = p.loc[p.treated == 1, y].to_numpy() * 100
    b = p.loc[p.treated == 0, y].to_numpy() * 100
    d = a.mean() - b.mean()
    loo = (a.sum() - a) / (len(a)-1) - b.mean()
    print(y, d, loo.min(), loo.max())
    for q in [.01, .05]:
        lo, hi = np.quantile(np.r_[a,b], [q,1-q])
        print(q, np.clip(a,lo,hi).mean()-np.clip(b,lo,hi).mean())
```

Official source catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange (retrieved 2026-12-18). Q3/Q4 archive bytes and daily panel unavailable in this run; no common-calendar or serial-dependence inference possible from aggregate data. No raw data published.
