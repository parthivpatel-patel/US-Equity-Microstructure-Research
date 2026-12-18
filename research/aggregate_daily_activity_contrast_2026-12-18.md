# Exploratory daily activity contrast (2026-12-18)

Input: roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. 2,262 securities, 68 provisionally treated. All trade totals and day counts positive.

Mean log change in trades per observed day: controls -0.04037797, treated 0.18777090. Unmatched contrast 0.22814887; matched contrast 0.20575197 (68 optimal pairs, same baseline covariates as prior matched-distance analysis). Exponentiated matched contrast 1.22844847. Median paired contrast 0.23292592.

Manuscript interpretation: activity changes differ between cohorts even after baseline matching, motivating explicit distinction between security-weighted and activity-weighted hidden execution outcomes. Activity is a contemporaneous outcome, not a valid baseline adjustment. This is descriptive, not causal; observed day counts do not establish common dates. No temporal inference or treatment authentication is possible from this aggregate file. The activity diagnostic was selected post hoc.

```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
d=pd.read_csv('roundlot_phase2_security_panel.csv')
assert (d[['trades_pre','trades_post','days_pre','days_post']]>0).all().all()
d['g']=np.log(d.trades_post/d.days_post)-np.log(d.trades_pre/d.days_pre)
z=d[['r_pre','v_pre']].assign(log=np.log1p(d.trades_pre))
z=(z-z.mean())/z.std()
a=d.treated==1
i,j=linear_sum_assignment(cdist(z[a],z[~a]))
x=d.loc[a,'g'].to_numpy()[i]-d.loc[~a,'g'].to_numpy()[j]
print(d.groupby('treated').g.agg(['mean','median']))
print(x.mean(),np.median(x),d.loc[a,'g'].mean()-d.loc[~a,'g'].mean(),np.exp(x.mean()))
```
