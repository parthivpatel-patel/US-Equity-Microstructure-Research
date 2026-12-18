# Aggregate observation-count sensitivity — 2026-12-17

Recovered historical panel SHA-256: 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Original archive provenance and treatment remain unverified.

| Sample | Treated | Controls | Hidden trade contrast pp | Hidden volume contrast pp |
|---|---:|---:|---:|---:|
| All |68|2194|-3.462929|-2.572053|
| 23 pre and 19 post observations |68|2162|-3.519147|-2.598211|

The 32 excluded controls have mean changes of -2.430043 and -1.073334 pp respectively. Restricting observation counts slightly increases both negative contrasts. This is a coverage sensitivity, not a verified common-calendar restriction: dates and exchange identifiers are absent. No causal or inferential claim. The historical SEC exceptions BRK.A, SEB and BH are absent under those exact ticker strings; this does not authenticate the symbol join or treatment. Official methodology: https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology.

```python
import pandas as pd
p=pd.read_csv('roundlot_phase2_security_panel.csv')
full=p.days_pre.eq(23)&p.days_post.eq(19)
for label,q in [('all',p),('full',p[full]),('incomplete',p[~full])]:
    print(label,q.groupby('treated').size(),100*q.groupby('treated')[['dr','dv']].mean())
    if q.treated.nunique()==2:
        print(100*(q[q.treated==1][['dr','dv']].mean()-q[q.treated==0][['dr','dv']].mean()))
```
