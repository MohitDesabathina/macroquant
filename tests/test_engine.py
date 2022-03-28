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

