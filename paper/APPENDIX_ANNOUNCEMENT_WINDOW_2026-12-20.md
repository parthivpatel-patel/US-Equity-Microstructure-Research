# Expanded cohort: announcement versus implementation window sensitivity

Exploratory supplement to the December 19 working paper. Input: [frozen expanded reconstruction JSON](https://github.com/parthivpatel-patel/US-Equity-Microstructure-Research/blob/b08406ae136c1232f28827a5781f947c02458a70/results/reconstructed_daily_2026-12-19.json), blob 5cf4ebd63e793d6021214360d480da6b7a9ee668. The 181-set broad 1:3 cohort is provisional and imbalanced. No new raw-data authentication.

For each outcome and window length n, subtract the mean of the n trading sessions immediately preceding the boundary from the mean of the n sessions starting at the boundary. October 1 is a potential announcement boundary, not a clean placebo. Pre-implementation windows must end before November 3; their overlapping absolute ranks are descriptive, not p-values. All values in percentage points.

| Outcome | Sessions each side | Nov 3 | Oct 1 | Pre windows | At least as extreme as Nov |
|---|---:|---:|---:|---:|---:|
| trades_gap_pp | 3 | -1.2988 | 0.5598 | 39 | 0 |
| trades_gap_pp | 5 | -1.1959 | 0.2614 | 35 | 2 |
| trades_gap_pp | 7 | -1.0192 | -0.1050 | 31 | 9 |
| trades_gap_pp | 10 | -1.2507 | -0.4758 | 25 | 11 |
| trades_gap_pp | 15 | -1.7390 | -1.1008 | 15 | 6 |
| volume_gap_pp | 3 | -0.4344 | 0.3959 | 39 | 22 |
| volume_gap_pp | 5 | -0.0657 | 0.2866 | 35 | 35 |
| volume_gap_pp | 7 | 0.0882 | 0.0302 | 31 | 24 |
| volume_gap_pp | 10 | -0.4022 | -0.3533 | 25 | 14 |
| volume_gap_pp | 15 | -0.7135 | -0.6062 | 15 | 8 |

Reproduction (Python standard library, run from repository root):

```python
import json
from statistics import mean
with open('results/reconstructed_daily_2026-12-19.json') as f:
    d = json.load(f)['matched']['daily_series']
i = next(i for i,x in enumerate(d) if x['date']==20251103)
o = next(i for i,x in enumerate(d) if x['date']==20251001)
for k in ('trades_gap_pp','volume_gap_pp'):
    for n in (3,5,7,10,15):
        def step(t):
            return mean(x[k] for x in d[t:t+n])-mean(x[k] for x in d[t-n:t])
        pre = [step(t) for t in range(n,i-n+1)]
        print(k,n,step(i),step(o),len(pre),sum(abs(x)>=abs(step(i)) for x in pre))
```

The analysis is conditional on the frozen daily aggregates, not a new security-level reconstruction. Window selection is exploratory; no causal or calibrated inferential interpretation is warranted. September primary-listing prices and operative lot assignments remain unresolved.
