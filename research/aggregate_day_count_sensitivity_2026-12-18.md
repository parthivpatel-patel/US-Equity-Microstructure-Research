# Observed-day count sensitivity (2026-12-18)

Exploratory aggregate-panel diagnostic, not a common-calendar test. Input: roundlot_phase2_security_panel.csv, 345329 bytes, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. This authenticates continuity with the recovered copy, not original SEC provenance.

| Sample | Treated | Controls | Hidden trade contrast (pp) | Hidden volume contrast (pp) |
|---|---:|---:|---:|---:|
| All | 68 | 2194 | -3.462929 | -2.572053 |
| 23 pre / 19 post observed days | 68 | 2162 | -3.519147 | -2.598211 |

No duplicate tickers or missing cells. The modal day-count restriction excludes 32 controls and no treated securities. Contrasts change little, but identical counts do not establish identical dates or exchange coverage. Selection on post-period availability can itself introduce bias. No causal or inferential claim is warranted.

```python
import pandas as pd
x = pd.read_csv("roundlot_phase2_security_panel.csv")
for y in [x, x[(x.days_pre == 23) & (x.days_post == 19)]]:
    print(y.groupby("treated").size())
    print(100*y.groupby("treated")[["dr","dv"]].mean().diff().iloc[-1])
print(x.Ticker.duplicated().sum(), x.isna().sum().sum())
```

Official source catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange . CTA October 28 2025 FAQ: https://www.ctaplan.com/publicdocs/ctaplan/CTA_Round_Lot_Changes_FAQ.pdf . Original ZIPs, date-level panel, and stock-specific assignments remain unverified.