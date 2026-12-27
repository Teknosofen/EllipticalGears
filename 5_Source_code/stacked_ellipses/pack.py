import pickle,numpy as np,math,json,sys
from shapely.affinity import rotate,translate
from shapely.geometry import box
from shapely import contains_xy
from scipy.signal import fftconvolve
F=pickle.load(open('fp.pkl','rb')); W,Hh=250,210; EDGE=8; GAP=4
def ras(p,d):
    q=p.buffer(d);b=q.bounds;x0,y0=math.floor(b[0]),math.floor(b[1]);X,Y=np.meshgrid(np.arange(x0,b[2]+1),np.arange(y0,b[3]+1))
    return contains_xy(q,X,Y).astype(np.float32),x0,y0
C={}
def g(n,a,d):
    k=(n,a,d)
    if k not in C:C[k]=ras(rotate(F[n],a,origin=(0,0)),d)
    return C[k]
rng=np.random.default_rng(int(sys.argv[1]));import time;t0=time.time();best=0
while time.time()-t0<420:
    occ=np.ones((Hh,W),np.float32);occ[EDGE:-EDGE,EDGE:-EDGE]=0;res=[]
    first=['platta','par1_vevhjul','par1_med_koppling'];rng.shuffle(first)
    todo=first+['par2_overhjul','par2_med_koppling','par3_overhjul','par3_sluthjul','vev']+['lock']*5
    for n in todo:
        pos=[]
        for a in ([0] if n=='lock' else rng.choice(np.arange(0,360,6),5 if len(res)<3 else 12,replace=False)):
            m,x0,y0=g(n,int(a),0.0)
            if m.shape[0]>Hh or m.shape[1]>W:continue
            c=fftconvolve(occ,m[::-1,::-1],'valid');ok=np.argwhere(c<.5)
            if len(ok)==0:continue
            w=rng.normal(size=2) if len(res)<3 else np.array([1,.3])
            i=ok[(ok@w).argmin()]; pos.append((float(i@w) if len(res)>=3 else rng.random(),int(a),int(i[1])-x0,int(i[0])-y0))
        if not pos:break
        _,a,x,y=min(pos);res.append((n,a,x,y));m,x0,y0=g(n,a,GAP);yy,xx=y+y0,x+x0
        A=occ[max(yy,0):yy+m.shape[0],max(xx,0):xx+m.shape[1]];B=m[max(-yy,0):,max(-xx,0):][:A.shape[0],:A.shape[1]];np.maximum(A,B,out=A)
    if len(res)>best:best=len(res);print(sys.argv[1],best,round(time.time()-t0),flush=True)
    if len(res)==13:json.dump(res,open(f'pack{sys.argv[1]}.json','w'));break
