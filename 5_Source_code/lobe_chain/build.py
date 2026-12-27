from core import *
from cham import slabs
import json, trimesh, os
from shapely.geometry import LineString, MultiPoint, box
order=[1,2,3,4,5]; d=[R[i]+R[i+1] for i in range(1,5)]
O={n:R[n]+AMP+ADD for n in R}
best=None; rng=np.random.default_rng(3)
for _ in range(150000):
    t=rng.uniform(.25,1.5,3); an=np.cumsum([0,*t])
    P=np.zeros((5,2))
    for i in range(4):P[i+1]=P[i]+d[i]*np.array([math.cos(an[i]),math.sin(an[i])])
    if any(np.hypot(*(P[i]-P[j]))<O[i+1]+O[j+1]+4 for i in range(5) for j in range(i+2,5)):continue
    sc=np.var(t)*3+an[-1]*-.12
    if best is None or sc<best[0]:
        for rot in np.linspace(0,2*np.pi,72):
            c,s=math.cos(rot),math.sin(rot);Q=P@np.array([[c,s],[-s,c]]);w=np.ptp(Q,axis=0)
            if w[0]<214 and w[1]<174: best=(sc,Q,an+rot,w);break
_,P,ang,w=best
print('axlar',P.round(2).tolist(),'spann',w,'svang',np.degrees(np.diff(ang)))
D={n:make(n) for n in R}
print({n:(round(D[n].area),len(D[n].exterior.coords),[round(x,1) for x in D[n].bounds]) for n in D})
# ingreppstest
worst=0;gaps=[];nonadj=9e9
for s0 in np.linspace(0,L,240,endpoint=False):
    ph=chain(order,ang,s0)
    q=[translate(rotate(D[n],ph[i],origin=(0,0),use_radians=True),*P[i]) for i,n in enumerate(order)]
    for i in range(4):
        worst=max(worst,q[i].intersection(q[i+1]).area); gaps.append(q[i].distance(q[i+1]))
    nonadj=min(nonadj,min(q[i].distance(q[j]) for i in range(5) for j in range(i+2,5)))
print('max overlapp mm2',worst,'min/max gap',min(gaps),max(gaps),'ej grannar',nonadj)
H=4.0;BORE=5.6
F={}
for n in D:
    f=D[n].difference(Point(0,0).buffer(BORE/2,64)); root=Polygon(pitch(n,np.linspace(0,n*L,2000*n,endpoint=False))).buffer(-DED)
    cut=None
    if n>=3:
        ring=root.buffer(-5).difference(Point(0,0).buffer(7.5 if n==3 else 9,64))
        sp=[LineString([(0,0),(99*math.cos(2*math.pi*k/n),99*math.sin(2*math.pi*k/n))]).buffer(3.2) for k in range(n)]
        if n==5: sp.append(Point(41,0).buffer(8,64))
        cut=ring.difference(unary_union(sp)).buffer(-2.5).buffer(2.5,32)
    if n==2: cut=unary_union([Point(x,0).buffer(4,64) for x in(-12,12)])
    if cut is not None: f=f.difference(cut)
    F[n]=f
def marks(n):
    m=[]
    for k in range(n):
        t=2*math.pi*k/n; r=R[n]+AMP-DED-2.7
        m.append(Point(r*math.cos(t),r*math.sin(t)).buffer(1.1,24))
        if n>1:
            t+=math.pi/n; r=R[n]-AMP-DED
            m.append(LineString([((r-1.4)*math.cos(t),(r-1.4)*math.sin(t)),((r-3.4)*math.cos(t),(r-3.4)*math.sin(t))]).buffer(.6,8))
    return unary_union(m)
ex=lambda p,h,z=0:(lambda m:(m.apply_translation([0,0,z]),m)[1])(trimesh.creation.extrude_polygon(p,h))
polys=lambda g:list(getattr(g,'geoms',[g]))
def cone(r1,r2,h,z):
    m=trimesh.creation.revolve([[0,0],[r1,0],[r2,h],[0,h]],sections=96);m.apply_translation([0,0,z]);return m
U3=lambda l:trimesh.boolean.union(l,engine='manifold')
D3=lambda a,b:trimesh.boolean.difference([a]+b,engine='manifold')
chx=lambda q,h:U3([ex(a,t+(.05 if i<3 else 0),z) for i,(a,z,t) in enumerate(slabs(q,h))])
mesh={}
for n in F:
    m=chx(F[n],H); m=D3(m,[ex(q,2,H-.8) for q in polys(marks(n))])
    if n==5: kn=[cone(6,4.2,5,H-.01),cone(4.2,4.8,15,H+4.9),cone(4.8,3.6,1.5,H+19.8)];[k.apply_translation([41,0,0]) for k in kn];m=U3([m]+kn)
    mesh[f'hjul_{n}']=m
T=4.0;BOSS=1.5;top=T+BOSS+H+.6
hull=unary_union([LineString(P).buffer(8,64)]+[Point(p).buffer(9.5,64) for p in P]).buffer(4,32).buffer(-4,32).simplify(.01); b=hull.bounds; off=np.array([(b[0]+b[2])/2,(b[1]+b[3])/2])
scr=[]
c=np.array(hull.centroid.coords[0])
cand=[(x,y) for x in np.arange(b[0],b[2],3) for y in np.arange(b[1],b[3],3) if hull.buffer(-9).contains(Point(x,y)) and min(np.hypot(*(P-[x,y]).T))>13]
if 0: s1=max(cand,key=lambda q:-q[0]+.5*q[1]); s2=max(cand,key=lambda q:np.hypot(q[0]-s1[0],q[1]-s1[1])); s3=max(cand,key=lambda q:min(np.hypot(q[0]-z[0],q[1]-z[1]) for z in(s1,s2)))
scr=[tuple((P[i]+P[i+1])/2) for i in (1,2,3)]
pl=[chx(hull,T)]
for p in P:
    for m in(cone(4.4,4.1,BOSS+.01,T-.01),cone(2.5,2.5,top-T-BOSS+.5,T+BOSS-.5),cone(1.8,1.8,4.4,top-.01),cone(1.8,1.4,.6,top+4.38)):
        m.apply_translation([*p,0]);pl.append(m)
m=U3(pl); cu=[]
for q in scr:
    for z in(cone(2.2,2.2,T+2,-1),cone(2.2,4.4,2.21,T-2.2)):
        z.apply_translation([*q,0]);cu.append(z)
m=D3(m,cu); m.apply_translation([*-off,0]); mesh['platta']=m
af=3.55; hexa=Polygon([(af/math.sqrt(3)*math.cos(k*math.pi/3),af/math.sqrt(3)*math.sin(k*math.pi/3)) for k in range(6)])
mesh['lock']=chx(Point(0,0).buffer(4.8,48).difference(hexa),4.0)
os.makedirs('stl',exist_ok=True)
for k,m in mesh.items():
    m.export(f'stl/{k}.stl'); print(k,m.is_watertight,m.is_volume,m.extents.round(1),round(m.volume/1000,1),'cm3',m.body_count)
rd=lambda ring:[[round(x,2),round(y,2)] for x,y in ring.simplify(.02).coords[:-1]]
fr=240; seq=[chain(order,ang,L*i/fr) for i in range(fr+1)]
import pickle;pickle.dump({**{f'hjul_{n}':F[n] for n in F},'platta':translate(hull,*-off),'lock':Point(0,0).buffer(4.8)},open('fp.pkl','wb'))
json.dump(dict(P=(P-off).round(3).tolist(),hull=rd(Polygon([(x-off[0],y-off[1]) for x,y in hull.exterior.coords]).exterior),
  scr=[[x-off[0],y-off[1]] for x,y in scr],gears=[dict(n=n,ext=rd(F[n].exterior),holes=[rd(h) for h in F[n].interiors],marks=[rd(h.exterior) for h in polys(marks(n))]) for n in order],
  ph=np.round(np.unwrap(np.array(seq),axis=0),4).tolist()),open('geo.json','w'),separators=(',',':'))
