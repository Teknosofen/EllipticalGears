from core import *
import pickle
print('a',a,'amp',AMP,'R',R)
rng=np.random.default_rng(1); O={n:R[n]+AMP+ADD for n in R}
best=[]
for order in itertools.permutations(range(1,6)):
    if order[0]>order[-1]: continue
    d=[R[order[i]]+R[order[i+1]] for i in range(4)]
    m=60000; A=rng.uniform(0,2*np.pi,(m,4)); A[:,0]=0
    P=np.zeros((m,5,2))
    for i in range(4): P[:,i+1]=P[:,i]+d[i]*np.stack([np.cos(A[:,i]),np.sin(A[:,i])],-1)
    ok=np.ones(m,bool)
    for i in range(5):
        for j in range(i+2,5): ok&=np.hypot(*(P[:,i]-P[:,j]).T)>O[order[i]]+O[order[j]]+3
    P=P[ok];A=A[ok]
    for rot in np.linspace(0,np.pi,24,endpoint=False):
        c,s=np.cos(rot),np.sin(rot);Q=P@np.array([[c,s],[-s,c]]); r=np.array([O[n] for n in order])[:,None]
        w=(Q+r).max(1)-(Q-r).min(1); pw=Q.max(1)-Q.min(1)
        sc=w[:,0]*w[:,1]*np.where((pw[:,0]<212)&(pw[:,1]<172),1,9)
        i=sc.argmin(); best.append((sc[i],order,(A[i]+rot).tolist(),w[i].tolist(),pw[i].tolist()))
best.sort(key=lambda x:x[0]); seen=set()
for x in best:
    if x[1] in seen: continue
    seen.add(x[1]); print(x)
    if len(seen)>9:break
