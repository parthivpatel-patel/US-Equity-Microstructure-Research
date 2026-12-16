# Temporal weighting falsification — December 16, 2026

Recomputed from recovered roundlot_pilot_daily.csv (SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba). Historical pilot script selects unchanged recorded assignments; its SHA-256 is 879f864e18706f89ac1b867ed22e7eba79bb9e69f64f77db04bb651bb308a27b. All three categories have 42 common observed dates. Original archive provenance and individual assignments remain unverified.

| Outcome | Lot | November pooled contrast (pp) | October 16 placebo (pp) |
|---|---:|---:|---:|
| Trade | 10 | -14.299217 | -4.345111 |
| Trade | 40 | -1.846215 | -0.911844 |
| Volume | 10 | -13.452930 | -2.756493 |
| Volume | 40 | -1.612181 | 1.188832 |

Manuscript interpretation: pooling numerators and denominators across dates changes the estimand from the typical observed day to the typical eligible execution or share. Relative to the previously reported equal-day contrasts, the 10-share November magnitudes increase materially. October placebo contrasts persist. These are exploratory descriptive contrasts, not treatment effects. Post-period denominator weights can themselves respond to market conditions. No security-level composition control or September coverage is available. The SEC methodology and September evaluation rule are documented at https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology and https://www.sec.gov/files/rules/proposed/2026/34-105655.pdf.

Reproduction (Python/pandas; local historical input required):
```python
import pandas as pd
p=pd.read_csv('roundlot_pilot_daily.csv')
for n,d in [('Hidden','TradesForHidden'),("HiddenVol('000)","TradeVolForHidden('000)")]:
    for cut in [20251103,20251016]:
        q=p if cut==20251103 else p[p.Date<20251103]
        g=q.assign(post=q.Date>=cut).groupby(['lot','post'])[[n,d]].sum()
        r=(100*g[n]/g[d]).unstack()
        c=r[True]-r[False]
        print(n,cut,(c-c.loc[100]).to_dict())
```
