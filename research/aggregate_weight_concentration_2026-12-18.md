# Exploratory baseline activity weighting and concentration — 2026-12-18

Input: roundlot_phase2_security_panel.csv, 345329 bytes, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Recovered historical aggregate, not authenticated original SEC archives. 2262 securities, 68 provisional treated, 2194 controls.

| Weight | Hidden trades contrast (pp) | Hidden volume contrast (pp) | Treated ESS | Control ESS |
|---|---:|---:|---:|---:|
| Equal | -3.462929 | -2.572053 | 68.00 | 2194.00 |
| Pre trades capped at pooled 95th percentile | -3.696829 | -2.468432 | 49.23 | 765.26 |
| Pre trades capped at pooled 99th percentile | -3.593596 | -2.172847 | 27.69 | 432.05 |
| Uncapped pre trades | -2.706392 | -1.006473 | 10.40 | 134.65 |

Baseline activity weights change the target population and concentrate the treated estimate in a small effective sample. ESS is a weight concentration diagnostic, not degrees of freedom or a serial-dependence correction. These are weighted averages of security-level changes, not ratios of pooled trade or share counts. No causal interpretation. Caps chosen exploratorily. No daily dates, exchange identifiers or verified assignments in input.

Reproduction:
```python
import pandas as pd
import numpy as np
x = pd.read_csv("roundlot_phase2_security_panel.csv")
for cap in [0,.95,.99,1]:
    w = np.ones(len(x)) if cap == 0 else x.trades_pre.clip(upper=x.trades_pre.quantile(cap))
    print(cap, [100*(np.average(x.loc[x.treated==1,y],weights=w[x.treated==1])-np.average(x.loc[x.treated==0,y],weights=w[x.treated==0])) for y in ["dr","dv"]])
    print("ESS", [(w[x.treated==t].sum()**2/(w[x.treated==t]**2).sum()) for t in [1,0]])
```

Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange
Rule context: https://www.sec.gov/files/rules/sro/finra/2025/34-104441.pdf
Original archives and stock-level treatment verification remain outstanding.
