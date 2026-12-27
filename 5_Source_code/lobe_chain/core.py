import numpy as np, itertools, math
from scipy.optimize import brentq
from scipy.special import ellipe
from shapely.geometry import Polygon, Point
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
M=1.5; N=15; E=0.40; PA=math.radians(25); ADD=1.0*M; DED=1.25*M; BACK=0.44
L=N*math.pi*M
a=L/(4*ellipe(E*E)); b=a*math.sqrt(1-E*E)
K=6000
# ellips kring brannpunkt: r som funktion av baglangd, s=0 vid storsta radien
u=np.linspace(0,2*math.pi,200001)
ds=np.sqrt((a*np.sin(u))**2+(b*np.cos(u))**2)
su=np.concatenate([[0],np.cumsum((ds[1:]+ds[:-1])/2*np.diff(u))]); su*=L/su[-1]
S=np.linspace(0,L,K+1); U=np.interp(S,su,u)
G=a*E*np.cos(U); dG=-a*E*np.sin(U)/np.sqrt((a*np.sin(U))**2+(b*np.cos(U))**2)
AMP=a*E
def th(R):
    f=np.sqrt(1-dG**2)/(R+G); return np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(S))])
R={n:brentq(lambda x:th(x)[-1]-2*math.pi/n,AMP+1,n*a*1.5) for n in range(1,6)}
TH={n:th(R[n]) for n in R}
def g(s): return np.interp(np.mod(s,L),S,G)
def theta(n,s):
    k=np.floor(np.asarray(s)/L); return k*2*math.pi/n+np.interp(s-k*L,S,TH[n])
def pitch(n,s):
    r=R[n]+g(s); t=theta(n,s); return np.stack([r*np.cos(t),r*np.sin(t)],-1)
def cutter(Nc=20):
    rp=Nc*M/2; rb=rp*math.cos(PA); ra=rp+DED; rf=rp-ADD-.5
    inv=lambda x:math.tan(x)-x
    half=math.pi/(2*Nc)+BACK/2/(2*rp)/math.cos(PA)*1.0
    rr=np.linspace(max(rb,rf),ra,14); pts=[]
    fl=[(r,half+inv(PA)-inv(math.acos(min(1,rb/r)))) for r in rr]
    for k in range(Nc):
        c=(k+.5)*2*math.pi/Nc
        pts+=[(rf*math.cos(c-fl[0][1]),rf*math.sin(c-fl[0][1]))]
        pts+=[(r*math.cos(c-h),r*math.sin(c-h)) for r,h in fl]
        pts+=[(r*math.cos(c+h),r*math.sin(c+h)) for r,h in fl[::-1]]
        pts+=[(rf*math.cos(c+fl[0][1]),rf*math.sin(c+fl[0][1]))]
    return Polygon(pts).buffer(0),rp
def make(n,step=0.12):
    s=np.linspace(0,n*L,n*3000,endpoint=False); P=pitch(n,s)
    blank=Polygon(P).buffer(ADD,32)
    C,rc=cutter(); cs=[]
    for x in np.arange(0,L,step):
        p=pitch(n,x); d=pitch(n,x+1e-2)-pitch(n,x-1e-2); d/=np.hypot(*d); nn=np.array([d[1],-d[0]])
        cs.append(translate(rotate(C,math.atan2(-nn[1],-nn[0])+x/rc,origin=(0,0),use_radians=True),*(p+rc*nn)))
    U1=unary_union(cs); U_=unary_union([rotate(U1,2*math.pi/n*k,origin=(0,0),use_radians=True) for k in range(n)])
    q=blank.difference(U_)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda z:z.area)
    return Polygon(q.exterior).buffer(-.12).buffer(.12).simplify(.008)
def chain(order,ang,s0):
    """rotationer for alla hjul nar forsta natets kontaktbage pa forsta hjulet ar s0"""
    out=[];s=s0;phi=ang[0]-theta(order[0],s);out.append(phi)
    for i in range(1,len(order)):
        sB=L/2-s; n=order[i]; phi=ang[i-1]+math.pi-theta(n,sB); out.append(phi)
        if i<len(order)-1:
            t=ang[i]-phi; k=math.floor(t/(2*math.pi/n)); tt=t-k*2*math.pi/n
            s=k*L+float(np.interp(tt,TH[n],S))
    return out
