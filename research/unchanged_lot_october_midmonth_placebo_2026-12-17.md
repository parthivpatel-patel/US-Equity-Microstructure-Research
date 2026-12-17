# Exploratory October midmonth placebo (2026-12-17)

Recovered roundlot_pilot_daily.csv SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba. Historical pilot uses recorded unchanged lot categories; assignment and composition not independently authenticated. October 1–31 contains 23 common dates. Split at October 16 (11 before, 12 after), chosen by session midpoint, not preregistered. Fit category-minus-100 daily rates in percentage points on intercept and placebo indicator, HAC lag 3.

| Outcome | Lot | Placebo difference pp | HAC SE pp |
|---|---:|---:|---:|
| Trade | 10 | -4.066640 | 0.826649 |
| Trade | 40 | -1.102433 | 0.443979 |
| Volume | 10 | -2.257194 | 1.186934 |
| Volume | 40 | 0.979640 | 0.703370 |

Pre-reform category gaps vary even without the November intervention. This is a separate exploratory falsification, not the original 68-treated matched placebo. Short series, multiple comparisons, unknown composition and lag sensitivity preclude definitive inference.

```python
import pandas as pd, numpy as np, statsmodels.api as sm
p=pd.read_csv('roundlot_pilot_daily.csv')
for o in ['hidden_trade_rate','hidden_volume_rate']:
    w=p.pivot(index='Date',columns='lot',values=o).sort_index()
    w=w[w.index<20251103]
    for lot in [10,40]:
        y=100*(w[lot]-w[100])
        x=sm.add_constant((np.arange(len(w))>=len(w)//2).astype(int))
        f=sm.OLS(y,x).fit(cov_type='HAC',cov_kwds={'maxlags':3})
        print(o,lot,f.params.iloc[1],f.bse.iloc[1])
```

Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange
Original archive bytes not authenticated. No raw data published.
