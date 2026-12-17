# Pre-event trade-count weighting and concentration sensitivity (2026-12-17)

Exploratory descriptive contrasts, not causal estimates. Historical input roundlot_phase2_security_panel.csv, 345329 bytes, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. Original SEC archive provenance remains unverified. 2262 securities, 68 provisionally treated and 2194 comparisons; no missing cells. No raw data redistributed.

Weights are pre-period trade counts raised to power a, normalized separately within each cohort. Effective sample size is (sum w)^2/sum(w^2), a concentration diagnostic, not inferential degrees of freedom.

| a | Trade contrast (pp) | Volume contrast (pp) | Treated ESS | Comparison ESS |
|---|---:|---:|---:|---:|
|0|-3.462929|-2.572053|68.00|2194.00|
|0.25|-3.557259|-2.533975|61.86|1830.19|
|0.5|-3.478856|-2.261772|42.20|1095.65|
|0.75|-3.195691|-1.744666|21.65|444.01|
|1|-2.706392|-1.006473|10.40|134.65|

Manuscript interpretation: negative contrasts persist across this weight grid, but trade-count weighting substantially concentrates the treated cohort and attenuates the volume contrast. This is a different estimand, not necessarily an improvement. Trade counts weight both outcomes; the volume result is not a pooled share-volume rate. No temporal inference, matched controls, or authenticated treatment assignment is claimed.

Reproduce:
```python
import pandas as p, numpy as n
x=p.read_csv('roundlot_phase2_security_panel.csv')
for a in [0,.25,.5,.75,1]:
    w=x.trades_pre**a
    print(a,[100*(n.average(x.loc[x.treated==1,y],weights=w[x.treated==1])-n.average(x.loc[x.treated==0,y],weights=w[x.treated==0])) for y in ['dr','dv']], [w[x.treated==i].sum()**2/(w[x.treated==i]**2).sum() for i in [1,0]])
```

Official source catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange . September evaluation rule: https://www.sec.gov/files/rules/sro/finra/2025/34-104441.pdf . Daily archives and Phase 430/436/472 not recovered in this run.
