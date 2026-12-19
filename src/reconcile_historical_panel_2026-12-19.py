"""Reconcile inherited 580,715-row panel and historical match IDs to recovered SEC archive bytes.
Original data and ticker-level membership are not published by this script.
"""
import argparse,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('--data-dir',type=Path,default=Path('.'));p.add_argument('--output',type=Path,default=Path('historical_reconciliation.json'));a=p.parse_args()
def locate(n):
    x=list(a.data_dir.rglob(n));assert len(x)==1,(n,x);return x[0]
def sha(b):return hashlib.sha256(b).hexdigest()
archive=locate('roundlot_phase64_reproducibility_2026-10-31.zip')
old_path='source_inputs/full_1to5_security_date_venue.csv.gz'
assign_path='source_inputs/actual_full_pool_1to3_assignments.csv'
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    old_bytes=z.read(next(n for n in z.namelist() if n.endswith(old_path)))
    assign_bytes=z.read(next(n for n in z.namelist() if n.endswith(assign_path)))
    expected=z.read(next(n for n in z.namelist() if n.endswith('source_checksums.sha256'))).decode()
    assert sha(old_bytes)==expected.splitlines()[1].split()[0]
    assert sha(assign_bytes)==expected.splitlines()[0].split()[0]
old=pd.read_csv(io.BytesIO(old_bytes),compression='gzip');matches=pd.read_csv(io.BytesIO(assign_bytes))
assert len(old)==580715 and old.Ticker.nunique()==408 and old.Date.nunique()==106 and old.Exchange.nunique()==14
assert len(matches)==204 and matches.treated.nunique()==68 and matches.control.nunique()==204
key=['Date','Ticker','Exchange'];metrics=['Hidden','TradesForHidden',"HiddenVol('000)","TradeVolForHidden('000)"]
assert not old.duplicated(key).any()
dates=set(old.Date);symbols=set(old.Ticker);frames=[];counts={}
for filename,months in [('individual_security_exchange_2025_q3.zip',['jul25.csv','aug25.csv','sep25.csv']),('individual_security_exchange_2025_q4.zip',['oct25.csv','nov25.csv'])]:
    path=locate(filename);counts[filename]={'sha256':sha(path.read_bytes()),'months':{}}
    with zipfile.ZipFile(path) as z:
        for m in months:
            n=kept=0
            for f in pd.read_csv(z.open(m),usecols=key+metrics+['Security'],chunksize=250000,low_memory=False):
                n+=len(f);f=f[f.Security.eq('Stock')&f.Ticker.isin(symbols)&f.Date.isin(dates)]
                f=f[f.TradesForHidden.gt(0)].dropna(subset=key+metrics)
                kept+=len(f);frames.append(f[key+metrics])
            counts[filename]['months'][m]={'raw_rows':n,'selected_rows_before_dedup':kept}
r=pd.concat(frames,ignore_index=True);identical=int(r.duplicated(key+metrics).sum())
r=r.drop_duplicates(key+metrics);conf=r.duplicated(key,keep=False);conflict=int(conf.sum());r=r[~conf].copy()
j=old.merge(r,on=key,how='outer',suffixes=('_historical','_recovered'),indicator=True,validate='one_to_one')
same=j[j._merge.eq('both')]
errs={c:float((same[c+'_historical']-same[c+'_recovered']).abs().max()) for c in metrics}
mismatches={c:int((same[c+'_historical']-same[c+'_recovered']).abs().gt(1e-7).sum()) for c in metrics}
o=pd.read_csv(locate('nasdaq_october_2025.csv'));n=pd.read_csv(locate('nasdaq_november_2025.csv(1).csv'))
for x in (o,n):x.drop(x.index[~x['Round Lot Size'].isin([1,10,40,100])|x.Symbol.isna()],inplace=True)
d=o[['Symbol','Round Lot Size']].merge(n[['Symbol','Round Lot Size']],on='Symbol',suffixes=('_oct','_nov'),validate='one_to_one')
d=d[d['Round Lot Size_oct'].eq(d['Round Lot Size_nov'])].set_index('Symbol')
treated=set(matches.treated);control=set(matches.control)
tlot=d.reindex(sorted(treated))['Round Lot Size_nov'];clot=d.reindex(sorted(control))['Round Lot Size_nov']
results={'historical_archive_sha256':sha(archive.read_bytes()),'historical_panel_sha256':sha(old_bytes),'historical_assignment_sha256':sha(assign_bytes),'historical_counts':{'rows':len(old),'tickers':len(symbols),'dates':len(dates),'venues':old.Exchange.nunique(),'treated':len(treated),'controls':len(control)},'source_archives':counts,'recovered_rows_after_filter':len(r),'duplicate_rows_removed':identical,'conflicting_rows_excluded':conflict,'outer_join_counts':{k:int(v) for k,v in j._merge.value_counts().items()},'max_abs_difference':errs,'value_mismatches_gt_1e_7':mismatches,'matched_assignment_snapshot_agreement':{'treated_below_100':int(tlot.lt(100).sum()),'treated_missing':int(tlot.isna().sum()),'controls_100':int(clot.eq(100).sum()),'controls_missing':int(clot.isna().sum())}}
# Recover historical phase 131; reproduce the daily matched gaps from raw-reconciled panel.
phase=locate('roundlot_phase131_reproducibility_2026-11-03.zip')
with zipfile.ZipFile(phase) as z:
    assert z.testzip() is None
    manifest=json.loads(z.read('phase131/manifest.json'))
    phase_data=z.read('phase131/daily_group_contrasts.csv')
    phase_output=z.read('phase131/window_sensitivity.csv')
    assert sha(phase_data)==manifest['source_sha256'] and sha(phase_output)==manifest['output_sha256']
historical_gaps=pd.read_csv(io.BytesIO(phase_data))
historical_gaps['Date']=historical_gaps.date.str.replace('-','').astype(int)
daily=r.groupby(['Date','Ticker'])[metrics].sum().reset_index()
daily['count']=100*daily.Hidden/daily.TradesForHidden
daily['volume']=100*daily["HiddenVol('000)"]/daily["TradeVolForHidden('000)"]
c=daily.merge(matches,left_on='Ticker',right_on='control',validate='many_to_one').groupby(['Date','treated'])[['count','volume']].mean().reset_index()
t=daily[daily.Ticker.isin(treated)].merge(c,left_on=['Date','Ticker'],right_on=['Date','treated'],suffixes=('_t','_c'),validate='one_to_one')
h=historical_gaps.merge(t,left_on=['Date','group'],right_on=['Date','Ticker'],validate='many_to_one')
assert len(h)==14416 and np.isfinite(h[['count_t','count_c','volume_t','volume_c']]).all().all()
max_error={}
gap={}
for outcome in ('count','volume'):
    q=h[h.outcome.eq(outcome)].copy();q['recomputed']=q[outcome+'_t']-q[outcome+'_c']
    max_error[outcome]=float((q.contrast-q.recomputed).abs().max())
    gap[outcome]=q.pivot(index='group',columns='Date',values='recomputed').sort_index().sort_index(axis=1)
    assert gap[outcome].shape==(68,106)
results['phase131']={'archive_sha256':sha(phase.read_bytes()),'internal_data_sha256':sha(phase_data),'internal_output_sha256':sha(phase_output),'rows_reconciled':len(h),'max_abs_difference_pp':max_error}
# Independent rebuild of original phase 131 window-sensitivity output.
rows=[]
ds=np.array(gap['count'].columns)
for outcome,g in gap.items():
    v=g.to_numpy()
    for window in (3,5,7,10,15):
        vals=[(ds[i],ds[i+window-1],float((v[:,i:i+window].mean(axis=1)-v[:,i-window:i].mean(axis=1)).mean())) for i in range(window,len(ds)-window+1)]
        nov=next(v for day,last,v in vals if day==20251103)
        octo=next(v for day,last,v in vals if day==20251006)
        places=[v for day,last,v in vals if last<20251103]
        rows.append({'outcome':outcome,'window_days':window,'november_pp':nov,'october6_pp':octo,'pre_placebo_count':len(places),'pre_placebo_at_least_as_negative':sum(v<=nov for v in places),'pre_placebo_at_least_as_extreme_abs':sum(abs(v)>=abs(nov) for v in places),'nov_minus_oct_pp':nov-octo})
expected_table=pd.read_csv(io.BytesIO(phase_output));actual_table=pd.DataFrame(rows)
pd.testing.assert_frame_equal(actual_table,expected_table,atol=1e-12,rtol=1e-12)
results['phase131']['window_sensitivity_rows_verified']=len(rows)
results['phase131']['window_sensitivity']=rows
# Exploratory joint block resampling on the original, fixed 68-group cohort.
# Matching not refit; date blocks sampled within each period; intervals are descriptive.
def hac(y,p):
    X=np.column_stack([np.ones(len(y)),p.astype(float)]);A=np.linalg.inv(X.T@X)
    b=A@X.T@y;G=X*(y-X@b)[:,None];S=G.T@G
    for k in range(1,4):
        z=G[k:].T@G[:-k];S+=(1-k/4)*(z+z.T)
    return float(b[1]),float(np.sqrt(max((A@S@A)[1,1],0)))
def test(v,pre,post,block):
    rng=np.random.default_rng(1906);pre=np.flatnonzero(pre);post=np.flatnonzero(post)
    def draw(idx):
        i=rng.integers(0,len(idx),size=(len(idx)+block-1)//block)
        return idx[(i[:,None]+np.arange(block)).ravel()[:len(idx)]%len(idx)]
    obs=float(v[:,post].mean()-v[:,pre].mean())
    y=v.mean(axis=0);idx=np.r_[pre,post];_,se=hac(y[idx],np.r_[np.zeros(len(pre)),np.ones(len(post))])
    boot=[]
    for _ in range(2000):
        m=rng.integers(0,len(v),size=len(v))
        boot.append(float(v[m][:,draw(post)].mean()-v[m][:,draw(pre)].mean()))
    return {'effect_pp':obs,'hac3_se_pp':se,'joint_block_range_pp':np.quantile(boot,[.025,.975]).tolist()}
windows={
 'september_midmonth':((ds>=20250901)&(ds<=20250915),(ds>20250915)&(ds<20251001)),
 'october_midmonth':((ds>=20251001)&(ds<=20251015),(ds>20251015)&(ds<20251101)),
 'november_vs_october':((ds>=20251001)&(ds<20251101),(ds>=20251103)&(ds<=20251128)),
 'october_vs_september':((ds>=20250901)&(ds<20251001),(ds>=20251001)&(ds<20251101))}
results['historical_matched_temporal']={label:{outcome:{str(block):test(g.to_numpy(),p,q,block) for block in (3,5,7)} for outcome,g in gap.items()} for label,(p,q) in windows.items()}

a.output.write_text(json.dumps(results,indent=2,allow_nan=False)+'\n');print(json.dumps(results,indent=2))
