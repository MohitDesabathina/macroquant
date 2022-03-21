from pathlib import Path
import numpy as np
import pandas as pd

prior=np.array([.9,.1])
transition=np.array([[.94,.06],[.25,.75]])
means=np.array([[0.,.7],[2.,.25]])
variances=np.array([[.45,.25],[6.,.25]])

def forward(x, *, explain=False):
    audit=[]
    prob=prior.copy()
    scores=[]
    ll=0.
    for row in x:
        components=-.5*(np.log(2*np.pi*variances)+(row-means)**2/variances)
        emission=components.sum(axis=1)
        if explain:
            audit.append([np.log(prob[1])-np.log(prob[0]),*(components[1]-components[0])])
        a=np.log(prob)+emission
        c=np.logaddexp(*a)
        post=np.exp(a-c)
        ll+=c
        scores.append(post)
        prob=post@transition
    if explain:
        return np.array(scores),ll,np.array(audit)
    return np.array(scores),ll

def read():
    return pd.read_csv(Path(__file__).parent/'data.csv')

def replay(data,months=12,cap=70,threshold=50):
    if not 1<=months<=12 or not 0<=cap<=100 or not 1<=threshold<=99:
        raise ValueError("Invalid scenario")
    if list(data)!=['series','period','released','value'] or data.duplicated(['series','period','released']).any():
        raise ValueError
    if not data.series.isin(['u','two','ten','gdp']).all() or not np.isfinite(data.value).all():
        raise ValueError
    if not (data.released.astype(str).str.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}").all()
            and data.period.astype(str).str.fullmatch(r"[0-9]{4}-[0-9]{2}").all()):
        raise ValueError("Use canonical release and period dates")
    dates=pd.to_datetime(data.released,format='%Y-%m-%d',errors='raise')
    if dates.isna().any() or not (dates>=pd.to_datetime(data.period,format='%Y-%m')).all():
        raise ValueError
    # An unordered file is safe because the vintage lookup sorts explicitly.
    records=sorted(zip(data.released,data.period,data.series,data.value))
    by={}
    stamps={}
    cursor=0
    xs=[]
    rows=[]
    u0=None
    periods=pd.period_range('2020-01',periods=months,freq='M')
    for t in periods:
        # One decision on the 10th of the following month.
        day=str(t+1)+'-10'
        while cursor<len(records) and records[cursor][0]<=day:
            date,p,key,val=records[cursor]
            by[key,p]=val
            stamps[key,p]=date
            cursor+=1
        try:
            u=by['u',str(t)]
            slope=by['ten',str(t)]-by['two',str(t)]
        except KeyError:
            raise ValueError('Required vintage missing') from None
        change=0 if u0 is None else u-u0
        u0=u
        xs.append([change,slope])
        bridge=2+1.5*(slope-.5)-6*change
        rows.append(dict(period=str(t),asof=day,unemployment=u,slope=slope,bridge=bridge,
                         labor_date=stamps['u',str(t)],two_date=stamps['two',str(t)],
                         ten_date=stamps['ten',str(t)],
                         contraction=t.month in (3,4)))
    f=pd.DataFrame(rows).set_index('period')
    scores,_,audit=forward(np.array(xs),explain=True)
    f[['prior_log_odds','labor_evidence','curve_evidence']]=audit
    f['stress']=scores[:,1]
    f['flag']=f.stress>=threshold/100
    f['risk']=cap/100*(1-f.stress)
    f['reserve']=1-f.risk
    f['advance']=[next((val for d,p,k,val in records if k=='gdp' and p==m and d<=rows[-1]['asof']),np.nan) for m in f.index]
    return f
