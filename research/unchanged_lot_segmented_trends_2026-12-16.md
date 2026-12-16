# Exploratory segmented trends, December 16, 2026

Recovered roundlot_pilot_daily.csv SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba; 126 rows, 42 common dates, 23 pre and 19 post. Historical roundlot_pilot.py SHA-256 879f864e18706f89ac1b867ed22e7eba79bb9e69f64f77db04bb651bb308a27b selects equal recorded October/November lot sizes; actual treatment remains unauthenticated.

Fit category-minus-100 daily rates in percentage points to intercept, centered session index, post indicator and their interaction. HAC lag 3, exploratory, not preregistered.

| Outcome | Lot | Level change | HAC SE | Slope change pp/session | HAC SE |
|---|---:|---:|---:|---:|---:|
| Trade |10|4.235628|3.218685|-1.025246|0.221901|
| Trade |40|-0.413552|0.733655|-0.000526|0.090973|
| Volume |10|3.293300|2.889496|-0.929236|0.218040|
| Volume |40|-0.947057|0.944067|-0.162166|0.093875|

The 10-share full-window negative contrasts coexist with positive fitted level changes and negative slope changes. This is specification sensitivity, not evidence of a causal discontinuity. Short series, unverified composition, multiple exploratory tests and possible spillovers limit inference. September pretrends and original matched-cohort inference remain unavailable.

Reproduce with recovered CSV, pandas, numpy and statsmodels:

```python
import pandas as pd, statsmodels.api as sm, numpy as np
p=pd.read_csv('roundlot_pilot_daily.csv')
for outcome in ['hidden_trade_rate','hidden_volume_rate']:
    w=p.pivot(index='Date',columns='lot',values=outcome).sort_index()
    t=np.arange(len(w))
    post=(w.index>=20251103).astype(int)
    k=sum(1-post)
    for lot in [10,40]:
        y=100*(w[lot]-w[100])
        X=np.column_stack([np.ones(len(w)),t-k,post,post*(t-k)])
        f=sm.OLS(y,X).fit(cov_type='HAC',cov_kwds={'maxlags':3})
        print(outcome,lot,f.params.iloc[2:],f.bse.iloc[2:])
```

Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange
Regulatory evaluation framework: https://www.sec.gov/files/rules/sro/finra/2025/34-104441.pdf
Original archive bytes and hashes not authenticated.
