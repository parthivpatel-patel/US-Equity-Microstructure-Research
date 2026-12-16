# Category-specific unchanged-lot falsification (2026-12-16)

Input: recovered roundlot_pilot_daily.csv, SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba. Historical selection caveat documented in research/unchanged_lot_daily_negative_control_2026-12-16.md. Original SEC archives remain unauthenticated.

Daily category rate minus 100-share rate, in percentage points; OLS intercept and post indicator, HAC lag 3 with finite-sample correction. Event uses 42 dates; October 16 placebo uses 23 dates. 

| Outcome | Lot | Split | Contrast pp | HAC SE pp |
|---|---:|---|---:|---:|
| Trade |10|Event|-11.027857|3.799629|
| Trade |10|Placebo|-4.066640|0.865118|
| Trade |40|Event|-1.955144|0.493696|
| Trade |40|Placebo|-1.102433|0.464641|
| Volume |10|Event|-8.603135|3.269484|
| Volume |10|Placebo|-2.257194|1.242170|
| Volume |40|Event|-1.664923|0.628081|
| Volume |40|Placebo|0.979640|0.736103|

Manuscript interpretation: category heterogeneity and pre-event contrasts undermine a homogeneous causal interpretation of smaller-lot membership. These are descriptive aggregate comparisons, not verified treatment effects. Short time series, exploratory cutoff and lag, possible spillovers and changing composition limit inference; no multiple-testing adjustment or security-level inference. September pretrends cannot be evaluated here.

Official context: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange and https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology

Reproduce:
```python
import pandas as pd
import statsmodels.api as sm
p=pd.read_csv('roundlot_pilot_daily.csv')
for n,d in [('Hidden','TradesForHidden'),("HiddenVol('000)","TradeVolForHidden('000)")]:
    g=p.assign(rate=100*p[n]/p[d]).pivot(index='Date',columns='lot',values='rate')
    for lot in [10,40]:
        y=g[lot]-g[100]
        for label,z,cut in [('event',y,20251103),('placebo',y[y.index<20251103],20251016)]:
            m=sm.OLS(z,sm.add_constant((z.index>=cut).astype(int))).fit(cov_type='HAC',cov_kwds={'maxlags':3,'use_correction':True})
            print(n,lot,label,m.params.iloc[1],m.bse.iloc[1])
```
