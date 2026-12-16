# Leave-one-date sensitivity (December 16, 2026)

Historical roundlot_pilot_daily.csv, SHA-256 9cd1e7f9fc89a2254211868e1a82cf97fd243bc860ad03eefa99409f94086bba. 126 rows, 42 common dates October 1–November 28, 2025. Recorded lot categories are not authenticated treatment changes.

| Outcome | Lot | Full contrast pp | Minimum leave-one-out | Maximum leave-one-out | Most influential omitted date |
|---|---:|---:|---:|---:|---|
| Trade | 10 | -11.027857 | -11.636993 | -10.194287 | 2025-11-19 |
| Trade | 40 | -1.955144 | -2.073018 | -1.818910 | 2025-11-03 |
| Volume | 10 | -8.603135 | -9.385358 | -7.695849 | 2025-11-19 |
| Volume | 40 | -1.664923 | -1.887663 | -1.411850 | 2025-10-17 |

Manuscript interpretation: all 168 single-date deletion contrasts remain negative; no single date explains the full-window differences. This does not contradict local-window attenuation, which may reflect sustained changes across multiple dates. This is an exploratory influence diagnostic, not a confidence interval or causal test. Security composition and original archive provenance remain unresolved.

Reproduction:
```python
import pandas as pd
d=pd.read_csv('roundlot_pilot_daily.csv')
for c in ['hidden_trade_rate','hidden_volume_rate']:
    x=d.pivot(index='Date',columns='lot',values=c)
    assert x.shape==(42,3) and not x.isna().any().any()
    for l in [10,40]:
        g=(x[l]-x[100])*100
        def contrast(s):
            return s[s.index>=20251103].mean()-s[s.index<20251103].mean()
        v=contrast(g)
        loo=pd.Series({i:contrast(g.drop(i)) for i in g.index})
        print(c,l,v,loo.min(),loo.max(),(loo-v).abs().idxmax())
```
Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange
Regulatory evaluation: https://www.sec.gov/files/rules/sro/finra/2025/34-104441.pdf
