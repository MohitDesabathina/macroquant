import pytest
from hmmlearn.hmm import GaussianHMM
from engine import *

def test_attribution():
    d=read()
    a=replay(d)
    odds=a.prior_log_odds+a.labor_evidence+a.curve_evidence
    np.testing.assert_allclose(1/(1+np.exp(-odds)),a.stress)
    for name in ['labor_date','two_date','ten_date']:
        assert (a[name]<=a['asof']).all()
    d.loc[len(d)]=['u','2020-03','2020-04-10',7.]
    assert replay(d,3).iloc[-1].labor_date=='2020-04-10'
    d.loc[0,'released']='2020-2-07'
    with pytest.raises(ValueError):
        replay(d)

def test_reference():
    m=GaussianHMM(n_components=2,covariance_type='diag',init_params='')
    m.startprob_=prior
    m.transmat_=transition
    m.means_=means
    m.covars_=variances
    r=replay(read())
    x=np.column_stack([r.unemployment.diff().fillna(0),r.slope])
    post,ll=forward(x)
    for i in range(1,len(x)+1):
        assert np.allclose(post[i-1],m.predict_proba(x[:i])[-1])
    assert ll==pytest.approx(m.score(x))

def test_vintage():
    d=read()
    a=replay(d,4)
    assert pd.isna(replay(d,3).advance.iloc[-1])
    assert a.advance.iloc[2]==-4.8
    d.loc[len(d)]=['u','2020-03','2020-05-11',5.0]
    d.loc[d.released>'2020-05-10','value']*=1.1
    pd.testing.assert_frame_equal(replay(d,4),a)
    assert np.allclose(replay(d).stress[:4],a.stress)
    d.loc[len(d)]=['u','2020-03','2020-04-08',7.]
    assert replay(d,4).unemployment.iloc[2]==7.

def test_data():
    d=read()
    r=replay(d)
    assert len(d)==40 and len(r)==12
    assert np.allclose(r.risk+r.reserve,1)
    assert r.advance.count()==3 and r.contraction.sum()==2
    assert r.stress.iloc[3]>.99
    for bad in (d.iloc[1:],pd.concat([d,d]),d.assign(value=np.nan)):
        with pytest.raises(ValueError):
            replay(bad)
