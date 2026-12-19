"""Exploratory reconstruction from recovered SEC and listing-market files.
Run from repository root: python src/reconstruct_daily.py --data-dir /path/to/inputs --output results/reconstruction.json
Requires Python, pandas, numpy, scipy. Data inputs are external and not redistributed.
"""
import argparse, hashlib, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

parser=argparse.ArgumentParser()
parser.add_argument('--data-dir', type=Path, default=Path('.'))
parser.add_argument('--output', type=Path, default=Path('reconstruction.json'))
args=parser.parse_args()
def locate(name):
    p=list(args.data_dir.rglob(name))
    if len(p)!=1: raise ValueError((name,p))
    return p[0]
names=['individual_security_2025_q3.zip','individual_security_2025_q4.zip','individual_security_exchange_2025_q3.zip','individual_security_exchange_2025_q4.zip','nasdaq_october_2025.csv','nasdaq_november_2025.csv(1).csv','NYSEGroupRLSymbolUpdates_20251001.txt','NYSEGroupRLSymbolUpdates_20251031.txt','roundlot_phase2_security_panel.csv']
paths={n:locate(n) for n in names}
out={'sources':{n:{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for n,p in paths.items()}}
EXPECTED_SHA256 = {'individual_security_2025_q3.zip': '466ff7e8e94673181c445aaf8a4a7a3754d5224d25a2b50fc863f61924e17e10', 'individual_security_2025_q4.zip': 'b2914b5b798bd0b9d049f788d5615678c5c9516aa9bc59a0593e009ee38e8a51', 'individual_security_exchange_2025_q3.zip': 'c41f8ac7befaf45c5065061145997329b1166a9057bc8785d698a72f16c7b2aa', 'individual_security_exchange_2025_q4.zip': '5f7b515f1804f10d6365a0d071d43a30f100453aee7eaa8929ac58400cea2188', 'nasdaq_october_2025.csv': '5f7a2fabdbffb591cda2e834b6feb91ac86d04a26319552c914e1a19be745348', 'nasdaq_november_2025.csv(1).csv': '467978743130661d088b5441854eb9e6b87ddf41d510ce3fad6b2536cf282966', 'NYSEGroupRLSymbolUpdates_20251001.txt': '5c8b1def584da6943946800575c6397a78cfb9836180ae809f244de840a89b29', 'NYSEGroupRLSymbolUpdates_20251031.txt': '40af12d8ddf73166330d54a96c2094f2f244c208e5bda0203567894a1f6822f4', 'roundlot_phase2_security_panel.csv': '2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb'}
for name, record in out['sources'].items():
    if record['sha256'] != EXPECTED_SHA256[name]:
        raise ValueError(f'Source fingerprint mismatch: {name}')
def nasdaq(n):
    x=pd.read_csv(paths[n]);x=x[x['Round Lot Size'].isin([1,10,40,100]) & x.Symbol.notna()].copy()
    assert not x.Symbol.duplicated().any()
    return x[['Symbol','Round Lot Size','Test Issue']].rename(columns={'Round Lot Size':'lot'})
def nyse(n):
    x=pd.read_csv(paths[n]);assert set(x['Measurement Month'])=={202509}
    assert not x.Symbol.duplicated().any()
    x['Ticker']=x.Symbol.str.strip().str.replace(r' ([A-Z])$',r'.\1',regex=True)
    assert not x.Ticker.duplicated().any()
    return x[['Ticker','Refsym','Listed Mic','Round Lot Size']].rename(columns={'Round Lot Size':'lot'})
a,b=nasdaq(names[4]),nasdaq(names[5])
m=a.merge(b,on='Symbol',suffixes=('_oct','_nov'),validate='one_to_one')
n1,n2=nyse(names[6]),nyse(names[7])
ny=n1.merge(n2,on='Ticker',suffixes=('_early','_late'),validate='one_to_one')
stable_n=m[m.lot_oct.eq(m.lot_nov)].copy()
stable_y=ny[ny.lot_early.eq(ny.lot_late)&ny.Refsym_early.eq(ny.Refsym_late)&ny['Listed Mic_early'].eq(ny['Listed Mic_late'])].copy()
hist=stable_n[['Symbol','lot_nov']].rename(columns={'Symbol':'Ticker','lot_nov':'lot'})
nas=stable_n[stable_n['Test Issue_oct'].eq('N')&stable_n['Test Issue_nov'].eq('N')][['Symbol','lot_nov']].rename(columns={'Symbol':'Ticker','lot_nov':'lot'}).assign(listing='Nasdaq')
ys=stable_y[['Ticker','lot_late','Listed Mic_late']].rename(columns={'lot_late':'lot','Listed Mic_late':'listing'})
overlap=set(nas.Ticker)&set(ys.Ticker)
ass=pd.concat([nas[~nas.Ticker.isin(overlap)],ys[~ys.Ticker.isin(overlap)]],ignore_index=True)
assert not ass.Ticker.duplicated().any()
ass['legacy']=ass.Ticker.map({'BRK.A':1,'SEB':1,'BH':10}).fillna(100)
ass['treated']=(ass.lot<ass.legacy).astype(int)
ass['increase']=ass.lot>ass.legacy
out['assignment']={'nasdaq_oct_rows':len(a),'nasdaq_nov_rows':len(b),'nasdaq_common':len(m),'nasdaq_changed_recorded_lot':int((m.lot_oct!=m.lot_nov).sum()),'nasdaq_stable_below_100':int((stable_n.lot_oct<100).sum()),'nyse_early_rows':len(n1),'nyse_late_rows':len(n2),'nyse_common':len(ny),'nyse_stable_identity_and_lot':len(stable_y),'cross_listing_conflicts_excluded':len(overlap),'legacy_exceptions':ass[ass.Ticker.isin(['BRK.A','SEB','BH'])][['Ticker','legacy','lot','treated','increase']].to_dict('records'),'stable_records':len(ass),'stable_reductions':int(ass.treated.sum())}
COL=['Date','Ticker','Security','Hidden','TradesForHidden',"HiddenVol('000)","TradeVolForHidden('000)",'PriceRank']
rename={'Hidden':'h','TradesForHidden':'t',"HiddenVol('000)":'hv',"TradeVolForHidden('000)":'tv'}
frames=[]; raw={}
for n in names[:2]:
 with zipfile.ZipFile(paths[n]) as z:
    csv=next(s for s in z.namelist() if s.endswith('.csv'))
    f=pd.read_csv(z.open(csv),usecols=COL,low_memory=False).rename(columns=rename)
    raw[n]={'rows':len(f),'stock_rows':int(f.Security.eq('Stock').sum()),'dates':int(f.Date.nunique()),'readme_crc':z.getinfo('README.txt').CRC}
    frames.append(f[f.Security.eq('Stock')].copy())
daily=pd.concat(frames,ignore_index=True)
daily=daily[daily.Date.between(20250901,20251128)]
# Keep only finite nonnegative numerators, positive denominators, numerators <= denominators.
valid=np.isfinite(daily[['h','t','hv','tv']]).all(axis=1)&daily.t.gt(0)&daily.tv.gt(0)&daily.h.ge(0)&daily.h.le(daily.t)&daily.hv.ge(0)&daily.hv.le(daily.tv)
out['source_daily']={'archives':raw,'rows_sep_nov':len(daily),'invalid_rows_excluded':int((~valid).sum()),'dates':sorted(map(int,daily.Date.unique()))}
historical_daily=daily[daily.t.gt(0)&daily.tv.gt(0)].copy()
daily=daily[valid].copy()
ndup=int(daily.duplicated().sum()); daily=daily.drop_duplicates(); conflict=daily.duplicated(['Date','Ticker'],keep=False); nconf=int(conflict.sum());daily=daily[~conflict].copy();out['source_daily'].update({'identical_selected_column_duplicates_removed':ndup,'conflicting_key_rows_excluded':nconf})
daily['r']=daily.h/daily.t;daily['v']=daily.hv/daily.tv
# Reproduce historical panel separately, before extra assignment filters.
d=historical_daily.merge(hist,on='Ticker',validate='many_to_one')
d=d[d.Date.ge(20251001)].copy();d['treated']=d.lot.lt(100).astype(int);d['period']=np.where(d.Date.lt(20251103),'pre','post')
g=d.groupby(['Ticker','treated','period']).agg(h=('h','sum'),t=('t','sum'),hv=('hv','sum'),tv=('tv','sum'),days=('Date','nunique'))
g['r']=g.h/g.t;g['v']=g.hv/g.tv
w=g[['r','v','days','t']].rename(columns={'t':'trades'}).unstack()
w.columns=['_'.join(c) for c in w.columns];w=w.dropna().reset_index()
w=w[w.days_pre.ge(10)&w.days_post.ge(10)];w['dr']=w.r_post-w.r_pre;w['dv']=w.v_post-w.v_pre
old=pd.read_csv(paths[names[-1]]);j=old.merge(w,on=['Ticker','treated'],suffixes=('_old','_new'),validate='one_to_one')
out['historical_replication']={'rows':len(w),'treated':int(w.treated.sum()),'legacy_rows':len(old),'matched_rows':len(j),'max_abs_difference':{c:float((j[c+'_old']-j[c+'_new']).abs().max()) for c in ['r_pre','r_post','v_pre','v_post','days_pre','days_post','trades_pre','trades_post','dr','dv']}}
# Join expanded cohort; exclude known historical increases and conflicting listing assignments.
data=daily.merge(ass[~ass.increase],on='Ticker',validate='many_to_one')
dates=sorted(daily.Date.unique())
sep=[x for x in dates if x<20251001];octo=[x for x in dates if 20251001<=x<20251103];nov=[x for x in dates if x>=20251103]
out['calendar']={'sep':len(sep),'oct':len(octo),'nov':len(nov)}
# balanced security/date sample, then match using September-only summaries
coverage=data.groupby('Ticker').Date.nunique()
eligible=coverage[coverage.eq(len(dates))].index
bal=data[data.Ticker.isin(eligible)].copy()
out['balanced_cohort']={'securities':len(eligible),'treatment':int(bal.drop_duplicates('Ticker').treated.sum()),'rows':len(bal),'listing_counts':bal.drop_duplicates('Ticker').groupby(['listing','treated']).size().unstack(fill_value=0).to_dict()}
s=bal[bal.Date.lt(20251001)].groupby(['Ticker','treated','listing']).agg(r=('r','mean'),v=('v','mean'),t=('t','mean'),price=('PriceRank','mean')).reset_index()
s['logt']=np.log1p(s.t); covars=['r','v','logt','price'];s=s.dropna(subset=covars)
# Match within listing group, unique controls; 1:3 if available. Standardize across the balanced securities.
z=(s[covars]-s[covars].mean())/s[covars].std(ddof=0);pairs=[]
for listing,ix in s.groupby('listing').groups.items():
    ti=s.index[(s.listing==listing)&s.treated.eq(1)].to_numpy();ci=s.index[(s.listing==listing)&s.treated.eq(0)].to_numpy()
    if not len(ti): continue
    if len(ci)<3*len(ti): raise RuntimeError((listing,len(ti),len(ci)))
    rr,cc=linear_sum_assignment(cdist(z.loc[np.repeat(ti,3)],z.loc[ci]))
    for k in range(len(ti)):
        idx=cc[rr//3==k]; assert len(idx)==3
        pairs.append([s.loc[ti[k],'Ticker'],*s.loc[ci[idx],'Ticker']])
pairs=np.asarray(pairs)
assert len(np.unique(pairs))==pairs.size
out['matched']={'sets':len(pairs),'controls':3*len(pairs),'daily_rows':int(len(pairs)*4*len(dates))}
sx=s.set_index('Ticker')
def smd(t,c):
    a=sx.loc[t,c].to_numpy(); b=sx.loc[cids,c].to_numpy()
    return float((a.mean()-b.mean())/np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2))
cids=pairs[:,1:].ravel()
out['matched']['smd']={c:smd(pairs[:,0],c) for c in covars}
# Daily pair differences; also pooled daily ratios, equal ticker weights; dates common by construction.
pan=bal.set_index(['Ticker','Date']).sort_index()
keys=pd.MultiIndex.from_product([pairs.ravel(),dates],names=['Ticker','Date'])
arr=pan.loc[keys,['h','t','hv','tv']].to_numpy().reshape(len(pairs),4,len(dates),4)
rates=arr[:,:,:,[0,2]]/arr[:,:,:,[1,3]]
diff=rates[:,0]-rates[:,1:].mean(axis=1)
periods={'sep':np.isin(dates,sep),'oct':np.isin(dates,octo),'nov':np.isin(dates,nov),'oct_early':np.array(dates)<=20251015,'oct_late':np.array(dates)>20251015}
periods['oct_early'] &= periods['oct'];periods['oct_late'] &= periods['oct']
def hac(x,lag):
    # OLS with intercept and period indicator; Newey-West sandwich, without small-sample multiplier.
    y,p=x;X=np.column_stack([np.ones(len(y)),p]);inv=np.linalg.inv(X.T@X);b=inv@X.T@y;u=y-X@b;G=X*u[:,None];S=G.T@G
    for k in range(1,lag+1):
        a=G[k:].T@G[:-k];S+=(1-k/(lag+1))*(a+a.T)
    return float(b[1]),float(np.sqrt(max((inv@S@inv)[1,1],0)))
def spec(before,after,lag=3,arr=arr,diff=diff):
    p,q=periods[before],periods[after];sub=p|q
    y=diff.mean(axis=0)
    num=arr[:,0].sum(axis=0);den=arr[:,1:].sum(axis=(0,1))
    pdiff=num[:,[0,2]]/num[:,[1,3]]-den[:,[0,2]]/den[:,[1,3]]
    # matched-set and date-block resampling, independent month/period blocks; sensitivity intervals only.
    rng=np.random.default_rng(4931);vals=[]
    def bsample(ids,L=5):
        starts=rng.integers(0,len(ids),size=(len(ids)+L-1)//L)
        return ids[(starts[:,None]+np.arange(L)).ravel()[:len(ids)]%len(ids)]
    for _ in range(1000):
        sets=rng.integers(0,len(diff),size=len(diff));pi=bsample(np.flatnonzero(p));qi=bsample(np.flatnonzero(q))
        vals.append((diff[sets][:,qi].mean(axis=(0,1))-diff[sets][:,pi].mean(axis=(0,1)))*100)
    ci=np.quantile(vals,[.025,.975],axis=0)
    return {label:{'equal_daily_pp':float((y[q,k].mean()-y[p,k].mean())*100),'pooled_daily_pp':float((pdiff[q,k].mean()-pdiff[p,k].mean())*100),'hac_se_pp':hac((y[sub,k],q[sub].astype(float)),lag)[1]*100,'joint_resampling_interval_pp':[float(ci[0,k]),float(ci[1,k])]} for k,label in enumerate(['trades','volume'])}
out['matched']['contrasts']={'nov_vs_oct':spec('oct','nov'),'oct_vs_sep':spec('sep','oct'),'oct_midmonth':spec('oct_early','oct_late')}
# September pretrend: first/second half, before published October assignments.
periods['sep_early']=periods['sep']&(np.array(dates)<=20250915)
periods['sep_late']=periods['sep']&(np.array(dates)>20250915)
out['matched']['contrasts']['sep_midmonth']=spec('sep_early','sep_late')
out['matched']['daily_series']=[{'date':int(date),'trades_gap_pp':float(y[0]*100),'volume_gap_pp':float(y[1]*100)} for date,y in zip(dates,diff.mean(axis=0))]
# Tighter one-to-one match on the same September covariates.
# Dummy matches maximize cardinality first, then minimize feasible distance.
out['caliper_matched']={}
for maxdist in (.25,.50,.75):
    tight=[]
    for listing in s.listing.unique():
        ti=s.index[(s.listing==listing)&s.treated.eq(1)].to_numpy()
        ci=s.index[(s.listing==listing)&s.treated.eq(0)].to_numpy()
        if len(ti)==0: continue
        cost=cdist(z.loc[ti],z.loc[ci]);penalty=10000.
        cost=np.where(cost<=maxdist,cost,penalty*2)
        rr,cc=linear_sum_assignment(np.column_stack([cost,np.full((len(ti),len(ti)),penalty)]))
        tight.extend([[s.loc[ti[i],'Ticker'],s.loc[ci[j],'Ticker']] for i,j in zip(rr,cc) if j<len(ci)])
    tight=np.asarray(tight)
    if len(tight)<2:
        out['caliper_matched'][str(maxdist)]={'sets':len(tight)};continue
    tk=pd.MultiIndex.from_product([tight.ravel(),dates],names=['Ticker','Date'])
    ta=pan.loc[tk,['h','t','hv','tv']].to_numpy().reshape(len(tight),2,len(dates),4)
    tr=ta[:,:,:,[0,2]]/ta[:,:,:,[1,3]]
    td=tr[:,0]-tr[:,1]
    def tight_smd(c):
        a=sx.loc[tight[:,0],c].to_numpy();b=sx.loc[tight[:,1],c].to_numpy()
        sd=np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2)
        return float((a.mean()-b.mean())/sd) if sd else None
    out['caliper_matched'][str(maxdist)]={'sets':len(tight),'control_count':len(tight),'caliper':maxdist,'smd':{c:tight_smd(c) for c in covars},'contrasts':{name:spec(x,y,arr=ta,diff=td) for name,x,y in [('nov_vs_oct','oct','nov'),('oct_vs_sep','sep','oct'),('oct_midmonth','oct_early','oct_late'),('sep_midmonth','sep_early','sep_late')]}}
# Pre-announcement September linear slope, in percentage points per five trading days.
y=diff.mean(axis=0)[periods['sep']];t=np.arange(len(y))/5
out['matched']['september_slope_pp_per_5days']={label:{'slope':hac((100*y[:,k],t),3)[0],'hac_se':hac((100*y[:,k],t),3)[1]} for k,label in enumerate(['trades','volume'])}
# Exchange files: reconstruct same matched securities, using explicit positive denominator per venue/date.
ex=[]
for n,months in [(names[2],['sep25.csv']),(names[3],['oct25.csv','nov25.csv'])]:
 with zipfile.ZipFile(paths[n]) as z:
    for month in months:
        counters={'raw_rows':0,'stock_rows':0,'matched_rows':0,'valid_rows':0}
        for f in pd.read_csv(z.open(month),usecols=COL[:-1]+['Exchange'],chunksize=250000,low_memory=False):
            counters['raw_rows']+=len(f)
            f=f[f.Security.eq('Stock')];counters['stock_rows']+=len(f)
            f=f[f.Ticker.isin(pairs.ravel())&f.Date.isin(dates)].rename(columns=rename);counters['matched_rows']+=len(f)
            valid=np.isfinite(f[['h','t','hv','tv']]).all(axis=1)&f.t.gt(0)&f.tv.gt(0)&f.h.ge(0)&f.h.le(f.t)&f.hv.ge(0)&f.hv.le(f.tv)
            f=f[valid];counters['valid_rows']+=len(f);ex.append(f[['Ticker','Date','Exchange','h','t','hv','tv']])
        out.setdefault('exchange_source',{})[month]=counters
ev=pd.concat(ex,ignore_index=True)
dup=int(ev.duplicated().sum());ev=ev.drop_duplicates();conf=ev.duplicated(['Ticker','Date','Exchange'],keep=False);nconf=int(conf.sum());ev=ev[~conf].copy()
out['exchange']={'matched_positive_rows':len(ev),'identical_selected_column_duplicates_removed':dup,'conflicting_key_rows_excluded':nconf,'venues':int(ev.Exchange.nunique()),'venue_results':[]}
# Per-venue strict complete matched sets on all dates, no imputation of absent cells.
for venue,f in ev.groupby('Exchange'):
    full=set(f.groupby('Ticker').Date.nunique().loc[lambda x:x.eq(len(dates))].index)
    p=pairs[np.isin(pairs,list(full)).all(axis=1)]
    if not len(p):
        out['exchange']['venue_results'].append({'venue':venue,'complete_sets':0});continue
    k=pd.MultiIndex.from_product([p.ravel(),dates],names=['Ticker','Date'])
    a=f.set_index(['Ticker','Date']).loc[k,['h','t','hv','tv']].to_numpy().reshape(len(p),4,len(dates),4)
    r=a[:,:,:,[0,2]]/a[:,:,:,[1,3]]
    d=r[:,0]-r[:,1:].mean(axis=1)
    x=(d[:,periods['nov']].mean(axis=(0,1))-d[:,periods['oct']].mean(axis=(0,1)))*100
    out['exchange']['venue_results'].append({'venue':venue,'complete_sets':len(p),'trades_pp':float(x[0]),'volume_pp':float(x[1])})
# Verify original archives' complete ZIP CRCs, including members outside the analysis window.
out['zip_integrity']={}
for name in names[:4]:
    with zipfile.ZipFile(paths[name]) as z:
        bad=z.testzip()
        out['zip_integrity'][name]={'crc_pass':bad is None,'failed_member':bad}
        if bad: raise RuntimeError((name,bad))
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='sources' and k!='matched'},indent=2))
print('MATCHED SUMMARY',json.dumps({k:v for k,v in out['matched'].items() if k!='daily_series'},indent=2))
