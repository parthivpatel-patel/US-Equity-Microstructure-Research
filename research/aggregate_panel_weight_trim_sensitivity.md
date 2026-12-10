# Exploratory aggregate-panel weight and composition sensitivity

Input: roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Local fingerprint only, not official authentication. 68 provisional treated, 2194 other securities. No raw data redistributed.

Differences in mean changes (treated minus other), percentage points:

| Specification | Trade count | Share volume |
|---|---:|---:|
| Equal weights | -3.462929 | -2.572053 |
| 1% within-group trimming | -3.459113 | -2.632383 |
| 5% trimming | -3.515069 | -2.633395 |
| 10% trimming | -3.559769 | -2.642802 |
| Pre-period trade weights | -2.706392 | -1.006473 |
| Post-period trade weights | -2.833004 | -1.682944 |
| Full day counts, equal weights | -3.519147 | -2.598211 |
| Full day counts, pre-period trade weights | -2.699152 | -1.005080 |

Full day counts retain 68 treated and 2162 other securities; this does not prove identical trading dates. Trade weights are not share-volume weights; post-period weights are potentially endogenous. All specifications are retrospective descriptive checks, not causal estimates. The attenuation of the volume contrast under pre-period trade weighting indicates estimand sensitivity despite stable signs under trimming. Daily pretrends, joint temporal/security inference and regulatory treatment verification remain unresolved.

Reproduction (Python, pandas, numpy; pass local input path):
```python
import sys
import pandas as pd
import numpy as np
p = pd.read_csv(sys.argv[1])
for label, d in [('all',p),('full counts',p[(p.days_pre==23)&(p.days_post==19)])]:
    for c in ['dr','dv']:
        for w in [None,'trades_pre','trades_post']:
            a,b = [np.average(g[c],weights=None if w is None else g[w]) for _,g in d.groupby('treated')]
            print(label,c,w,100*(b-a))
        for q in [0.01,0.05,0.10]:
            a,b = [g[c].sort_values().to_numpy() for _,g in d.groupby('treated')]
            def trim(x):
                k=int(len(x)*q)
                return x[k:len(x)-k].mean()
            print(label,c,q,100*(trim(b)-trim(a)))
```
