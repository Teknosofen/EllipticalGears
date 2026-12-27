from cham import slabs
from functools import reduce
import json,math,pickle,os,numpy as np,cadquery as cq,trimesh
from shapely.geometry import Polygon,Point,LineString,MultiPoint
from shapely.affinity import rotate,translate
from shapely.ops import unary_union
d=json.load(open('d.json'));TH=np.array(d['th']);g=[Polygon(x['pts']) for x in d['g']];a=[x['a'] for x in d['g']]
E0=.4;psi=[-.42,.62,-.5];P=[np.zeros(2)]
for i in range(3):P.append(P[i]+2*a[i]*np.array([math.cos(psi[i]),math.sin(psi[i])]))
P=np.array(P);off=(P.max(0)+P.min(0))/2;P=P-off
th=lambda s:math.floor(s)*2*math.pi+float(np.interp((s-math.floor(s))*360,range(361),TH))
inv=lambda t:math.floor(t/2/math.pi)+float(np.interp(t%(2*math.pi),TH,range(361)))/360
def pose(x,tw):
    f=[]
    for i in range(3):
        y=th(.5-inv(x));f+=[psi[i]-x,psi[i]+math.pi-y];x=y-math.pi+tw
    return f
p0=pose(.7,0);dl=[p0[2]-p0[1],p0[4]-p0[3]]
H=4;G=.6;T=4;Z=[5.6+i*(H+G) for i in range(3)];ZA=Z[2]+H+G
def spl(ro,ri,n=12):
    q=[]
    for k in range(n):
        c=2*math.pi*k/n
        for da,r in((-.17,ri),(-.09,ro),(.09,ro),(.17,ri)):q.append((r*math.cos(c+da),r*math.sin(c+da)))
    return Polygon(q)
SP=spl(6.2,5.3);SA=spl(7.6,6.7);CL=.2
def wp(p,h,z=0):
    f=lambda r:cq.Workplane('XY',origin=(0,0,z)).polyline([(float(x),float(y)) for x,y in list(r.coords)[:-1]]).close().extrude(h)
    s=f(p.exterior)
    for i in p.interiors:s=s.cut(f(i))
    return s
chw=lambda q,h:reduce(lambda a,b:a.union(b),[wp(a,t,z) for a,z,t in slabs(q,h)])
def cy(x,y,r1,r2,h,z):
    v=cq.Vector(float(x),float(y),z);return cq.Workplane(obj=cq.Solid.makeCylinder(r1,h,v) if r1==r2 else cq.Solid.makeCone(r1,r2,h,v))
S={}
PR=3.0;BR=3.3;PR0=4.0;BR0=4.3
def line(ang,r0,r1,w=.45):return LineString([(r*math.cos(ang),r*math.sin(ang)) for r in(r0,r1)]).buffer(w,8)
def gear(i,bore):
    # bore ar en 2D-form (axelhal eller raffelhal) sa att fasningen aven tar hal
    s=chw(g[i].difference(Point(2*a[i]*E0,0).buffer(4.5,48)).difference(bore),H)
    return s.cut(cy(a[i]*(1+E0)-1.875-2.7,0,1.1,1.1,2,H-.8))
b=lambda r:cy(0,0,r,r,60,-1)
hl=lambda r:Point(0,0).buffer(r,48)
def male(s,z,r,sp,top,bore):
    s=s.union(cy(0,0,r,r,z-H+.01,H-.01)).union(wp(sp,top-z+.01-.6,z-.01)).union(wp(sp.buffer(-.25),.6,top-.6))
    s=s.cut(cy(0,0,bore,bore,60,H-1))
    return s.cut(wp(line(0,bore-.5,9,.4),2,top-.8))
S['par1_vevhjul']=male(gear(0,hl(BR0)),ZA-Z[0],8.2,SA,ZA-Z[0]+H-.2,BR0)
S['par1_med_koppling']=male(gear(0,hl(BR)),H+G,7.4,SP,H+G+H-.2,BR)
S['par2_med_koppling']=male(gear(1,hl(BR)),H+G,7.4,SP,H+G+H-.2,BR)
fem=lambda i,dd:gear(i,rotate(SP.buffer(CL,join_style=2),-dd,origin=(0,0),use_radians=True)).cut(wp(line(-dd,6.9,8.7),2,H-.8))
S['par2_overhjul']=fem(1,dl[0]);S['par3_overhjul']=fem(2,dl[1])
S['par3_sluthjul']=gear(2,hl(BR))
arm=unary_union([Point(0,0).buffer(12,48),LineString([(0,0),(32,0)]).buffer(6,24)]).buffer(4,24).buffer(-4,24).simplify(.01)
v=chw(arm.difference(SA.buffer(CL,join_style=2)),H)
for c in((5.4,4.3,4,H-.01),(4.3,4.9,13,H+3.98),(4.9,3.7,1.4,H+16.97)):v=v.union(cy(32,0,*c))
S['vev']=v
hull=MultiPoint(P).convex_hull.buffer(17,48).simplify(.01);pl=chw(hull,T)
top=[ZA+H+G,Z[1]+H+G,Z[2]+H+G,Z[2]+H+G];seat=[Z[0],Z[0],Z[1],Z[2]];br=[7,5.2,5,4.2]
for i,(x,y) in enumerate(P):
    pr=PR0 if i==0 else PR
    pl=pl.union(cy(x,y,br[i],br[i],seat[i]-T+.01,T-.01)).union(cy(x,y,pr,pr,top[i]-T,T)).union(cy(x,y,1.8,1.8,3.3,top[i]-.01)).union(cy(x,y,1.8,1.4,.5,top[i]+3.28))
pl=pl.union(cy(*P[3],6.5,6.5,Z[1]-G-T+.01,T-.01))
scr=[(P[0]+P[1])/2,(P[2]+P[3])/2]
for x,y in scr:pl=pl.cut(cy(x,y,2.2,2.2,T+2,-1)).cut(cy(x,y,2.2,4.4,2.21,T-2.2))
S['platta']=pl
hx=Polygon([(3.55/math.sqrt(3)*math.cos(k*math.pi/3),3.55/math.sqrt(3)*math.sin(k*math.pi/3)) for k in range(6)])
S['lock']=chw(Point(0,0).buffer(8.8,48).difference(hx),4)
os.makedirs('stl',exist_ok=True);M={}
for k,s in S.items():
    cq.exporters.export(s,f'stl/{k}.stl',tolerance=.02,angularTolerance=.12);m=trimesh.load(f'stl/{k}.stl');m.merge_vertices();M[k]=m
    print(k,s.val().isValid(),s.solids().size(),m.is_watertight,m.extents.round(1),round(m.volume/1000,1))
names=['par1_vevhjul','par1_med_koppling','par2_overhjul','par2_med_koppling','par3_overhjul','par3_sluthjul'];zz=[0,0,1,1,2,2]
def place(x,tw):
    f=pose(x,tw);L=[('platta',0,0,0,0)]
    L+=[(n,*P[(j+1)//2],Z[zz[j]],f[j]) for j,n in enumerate(names)]
    L.append(('vev',*P[0],ZA,f[0]));L+=[('lock',*P[i],top[i],0) for i in range(4)];return L
def tm(l):
    m=trimesh.Trimesh(M[l[0]].vertices.copy(),M[l[0]].faces);m.apply_transform(trimesh.transformations.rotation_matrix(l[4],[0,0,1]));m.apply_translation(l[1:4]);return m
worst={}
for tw in(0,math.pi/2,math.pi):
    for x in np.linspace(-3.1,3.1,30):
        L=place(x,tw);q=[tm(l) for l in L]
        for i in range(len(q)):
            for j in range(i):
                A,B=q[i].bounds,q[j].bounds
                if (A[0]>B[1]).any() or (B[0]>A[1]).any():continue
                if L[i][0]=='lock' and L[j][0]=='platta':continue
                V=trimesh.boolean.intersection([q[i],q[j]],engine='manifold').volume
                if V>1e-3:worst[(L[j][0],L[i][0])]=max(V,worst.get((L[j][0],L[i][0]),0))
print('kollisioner mm3',worst)
col={'par1':(.89,.28,.18),'par2':(.96,.76,.24),'par3':(1,.96,.88)}
A=cq.Assembly(name='staplade_ellipser')
for i,l in enumerate(place(2.2,0)):
    A.add(S[l[0]],name=f'{l[0]}_{i}',color=cq.Color(*col.get(l[0][:4],(.1,.18,.2))),loc=cq.Location(cq.Vector(*map(float,l[1:4])),cq.Vector(0,0,1),math.degrees(l[4])))
A.export('staplade_ellipser_montering.step')
r=cq.importers.importStep('staplade_ellipser_montering.step');print('step',r.solids().size())
fp={'platta':hull,'vev':arm,'lock':Point(0,0).buffer(8.8)}
for n,i in zip(names,(0,0,1,1,2,2)):fp[n]=g[i]
pickle.dump(fp,open('fp.pkl','wb'));trimesh.util.concatenate([tm(l) for l in place(2.2,0)]).export('mont.stl')
