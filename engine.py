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

