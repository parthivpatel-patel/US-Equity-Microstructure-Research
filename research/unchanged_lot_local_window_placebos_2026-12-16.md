# Local-window falsification, December 16, 2026

Recovered roundlot_pilot_daily.csv SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba; historical pilot code selects unchanged recorded lot assignments. 42 common observed dates, 23 October and 19 November. Original archive provenance and stock assignments remain unauthenticated.

Compare nine observed sessions immediately before and after November 3 against every feasible nine-versus-nine October split. Six overlapping placebo windows are available. All results are percentage points, category rate minus 100-share rate.

| Outcome | Lot | Event | Placebo min | Placebo max | Absolute exceedances / 6 |
|---|---:|---:|---:|---:|---:|
| Trade | 10 | -0.493463 | -4.310098 | -3.538415 | 6 |
| Trade | 40 | -0.826704 | -1.928704 | -0.001653 | 5 |
| Volume | 10 | -0.259943 | -3.451401 | -2.032196 | 6 |
| Volume | 40 | -1.147138 | -0.698741 | 1.892343 | 1 |

Manuscript interpretation: the large full-window 10-share contrasts are not robust to local event windows; October changes exceed the local event magnitude at every feasible split for both 10-share outcomes. Overlapping windows are dependent, and exceedance counts are descriptive, not randomization p-values. Nine sessions chosen exploratorily, not preregistered. No causal interpretation, no security-level composition control, no September coverage.

Official context: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange and https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology

```python
import pandas as pd
p=pd.read_csv('roundlot_pilot_daily.csv')
for n,d in [('Hidden','TradesForHidden'),("HiddenVol('000)","TradeVolForHidden('000)")]:
    g=p.assign(rate=100*p[n]/p[d]).pivot(index='Date',columns='lot',values='rate').sort_index()
    assert g.shape==(42,3) and g.notna().all().all()
    for lot in [10,40]:
        y=g[lot]-g[100]
        pre=y[y.index<20251103]; post=y[y.index>=20251103]
        h=9
        placebo=[pre.iloc[k:k+h].mean()-pre.iloc[k-h:k].mean() for k in range(h,len(pre)-h+1)]
        event=post.iloc[:h].mean()-pre.iloc[-h:].mean()
        print(n,lot,event,len(placebo),min(placebo),max(placebo),sum(abs(x)>=abs(event) for x in placebo))
```
