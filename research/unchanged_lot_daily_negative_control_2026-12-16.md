# Unchanged-lot daily negative control (2026-12-16)

Recovered Library files: roundlot_pilot_daily.csv (SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba), roundlot_pilot.py (879f864e18706f89ac1b867ed22e7eba79bb9e69f64f77db04bb651bb308a27b). Original SEC archives not authenticated. The historical script explicitly selects symbols whose October and November lot sizes are equal. Therefore the lower-lot group is NOT a verified reform-treated cohort; its historical label "treated" is misleading. This is a negative-control-style descriptive contrast, not proof of no exposure (spillovers and directory semantics remain possible).

126 unique date-lot rows, 42 dates, 23 October and 19 November sessions, all three lot categories 10, 40, 100 present on each date. November 27 absent. Pool counts for lots 10 and 40, divide by their pooled denominators, subtract lot-100 rate each day, multiply by 100. Regress daily gap on post indicator with intercept. October 16 is an exploratory placebo split. HAC standard errors with finite-sample correction; short series, no causal interpretation.

| Outcome | Split | Days | Contrast pp | HAC SE lag 1 | lag 3 | lag 5 |
|---|---|---:|---:|---:|---:|---:|
| Trade | Nov 3 |42|-2.682136|0.576695|0.694434|0.781751|
| Volume | Nov 3 |42|-2.159253|0.657784|0.750011|0.806792|
| Trade | Oct 16 |23|-1.115217|0.562393|0.465346|0.477118|
| Volume | Oct 16 |23|0.966530|0.784845|0.743184|0.719632|

Manuscript implication: sizable event-window contrasts can occur even among symbols classified as unchanged by historical directory snapshots. This challenges interpreting lower-lot versus 100-share comparisons as treatment effects. The recovered daily aggregates do not identify individual securities, exchange composition, September pretrends or the original 68/204 cohort. HAC addresses temporal dependence in the aggregate gap only, not security-level inference. The split and lags were chosen exploratorily.

Official context: https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology ; https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange

Reproduction (local recovered CSV, pandas and statsmodels):
```python
import pandas as pd
import statsmodels.api as sm
p=pd.read_csv('roundlot_pilot_daily.csv')
assert not p.duplicated(['Date','lot']).any()
assert p.groupby('Date').lot.nunique().eq(3).all()
for num,den in [('Hidden','TradesForHidden'),("HiddenVol('000)","TradeVolForHidden('000)")]:
    a=p.assign(group=p.lot.lt(100)).groupby(['Date','group'])[[num,den]].sum()
    g=(a[num]/a[den]).unstack()
    y=(g[True]-g[False])*100
    for label,z,cut in [('event',y,20251103),('placebo',y[y.index<20251103],20251016)]:
        x=sm.add_constant((z.index>=cut).astype(int))
        for lag in [1,3,5]:
            m=sm.OLS(z,x).fit(cov_type='HAC',cov_kwds={'maxlags':lag,'use_correction':True})
            print(num,label,len(z),lag,m.params.iloc[1],m.bse.iloc[1])
```
