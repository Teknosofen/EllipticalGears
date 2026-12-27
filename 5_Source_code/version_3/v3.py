# Version 3: nya bottenplattor, bryggor och storre lock. Hjulen fran version 2 ar oforandrade.
# Kors: python3 v3.py lobe | stack   (V2 = mappen med version 2:s kallkod och STL-filer)
import sys,os,json,math,pickle,numpy as np,cadquery as cq,trimesh
from functools import reduce
from shapely.geometry import Polygon,Point,LineString,MultiPoint
from shapely.affinity import translate
from shapely.ops import unary_union
V2='/home/claude/v2/';sys.path.insert(0,V2);from cham import slabs
W=sys.argv[1];LOBE=W=='lobe'
T=4.0;SP=.4            # plattans tjocklek, hojdspel (var 0,6)
def wp(p,h,z=0):
    p=p.simplify(.01);f=lambda r:cq.Workplane('XY',origin=(0,0,z)).polyline([(float(x),float(y)) for x,y in list(r.coords)[:-1]]).close().extrude(h)
    s=f(p.exterior)
    for i in p.interiors:s=s.cut(f(i))
    return s
chw=lambda q,h:reduce(lambda a,b:a.union(b),[wp(a,t,z) for a,z,t in slabs(q,h)])
def cy(x,y,r1,r2,h,z):
    v=cq.Vector(float(x),float(y),float(z));return cq.Workplane(obj=cq.Solid.makeCylinder(r1,h,v) if r1==r2 else cq.Solid.makeCone(r1,r2,h,v))
C=lambda p,r:Point(*p).buffer(r,48)
hexa=lambda p,af=3.55:Polygon([(p[0]+af/math.sqrt(3)*math.cos(k*math.pi/3),p[1]+af/math.sqrt(3)*math.sin(k*math.pi/3)) for k in range(6)])
if LOBE:
    G=json.load(open(V2+'lobe/geo.json'));P=np.array(G['P']);fp=pickle.load(open(V2+'lobe/fp.pkl','rb'))
    seat=[5.6]*5;rs=[5,9,12,15,18];pin=[2.6]*5;top=[5.6+4+SP]*5
    hull=unary_union([LineString(P).buffer(8,48)]+[C(p,r+1.5 if r>8 else 9.5) for p,r in zip(P,rs)]).buffer(4,32).buffer(-4,32)
    scr=G['scr'];B=[0,1,2,3];hx={0,3};capr=10
else:
    sys.argv=['x'];src=open(V2+'stack/build.py').read();os.chdir(V2+'stack');ns={}
    exec(src.split('H=4;G=.6')[0].replace('from cham','from cham'),ns);P=ns['P'];pose=ns['pose'];os.chdir('/home/claude/v3')
    Z=[5.6,10.2,14.8];ZA=19.4
    seat=[Z[0],Z[0],Z[1],Z[2]];rs=[11,11,5.8,4.4];pin=[4.1,3.1,3.1,3.1];top=[ZA+4+SP,Z[1]+4+SP,Z[2]+4+SP,Z[2]+4+SP]
    hull=MultiPoint(P).convex_hull.buffer(17,48);scr=[(P[0]+P[1])/2,(P[2]+P[3])/2];B=[1,2,3];hx={1,3};capr=None
pl=chw(hull,T)
for i,(x,y) in enumerate(P):
    pl=pl.union(cy(x,y,rs[i],rs[i],seat[i]-T+.01,T-.01)).union(cy(x,y,pin[i],pin[i],top[i]-T,T))
    pl=pl.union(cy(x,y,pin[i]+.4,pin[i],.4,seat[i]-.001))      # halkal vid axelns fot, gar in i hjulets fas
    pl=pl.union(cy(x,y,1.8,1.8,3.3,top[i]-.01)).union(cy(x,y,1.8,1.4,.5,top[i]+3.28))
if not LOBE:pl=pl.union(cy(*P[3],6.5,6.5,Z[1]-.6-T+.01,T-.01))
for x,y in scr:pl=pl.cut(cy(x,y,2.2,2.2,T+2,-1)).cut(cy(x,y,2.2,4.4,2.21,T-2.2))
# brygga: 10 mm bred, dynor runt axlarna 0,6 mm lagre an bandet sa att bara dynorna kan nudda hjulen
zb=max(top[i] for i in B);line=LineString([P[i] for i in B]);TB=4.0;pad=8.0
hole=lambda i:hexa(P[i]) if i in hx else C(P[i],1.95)
band=unary_union([line.buffer(5,48)]+[C(P[i],pad) for i in B]).buffer(3,32).buffer(-3,32)
br=wp(band,TB-.6-.4,.6).union(wp(band.buffer(-.4),.41,TB-.41))
for i in B:br=br.union(wp(C(P[i],pad),1.0+zb-top[i],top[i]-zb))
for i in B:br=br.cut(wp(hole(i),20,-10)).cut(cy(*P[i],2.7,1.9,.8,top[i]-zb-.001))
S={'platta_v3':pl,'brygga_v3':br}
if capr:S['lock_stort_v3']=chw(C((0,0),capr).difference(hexa((0,0))),4)
os.makedirs(W,exist_ok=True);M={}
def exp(k,s):
    f=f'{W}/{k}.stl';cq.exporters.export(s,f,tolerance=.02,angularTolerance=.12);m=trimesh.load(f);m.merge_vertices();return m
for k,s in S.items():
    M[k]=exp(k,s);print(k,s.val().isValid(),s.solids().size(),M[k].is_watertight,M[k].extents.round(1),round(M[k].volume/1000,1))
D=V2+W+'/stl/'
for f in os.listdir(D):
    m=trimesh.load(D+f);m.merge_vertices();M[f[:-4]]=m
if LOBE:
    fr=range(0,240,6);names=[f'hjul_{n}' for n in range(1,6)]
    gear=lambda k:[(names[i],*P[i],5.6,G['ph'][k][i]) for i in range(5)];bl=[('lock_stort_v3',*P[4],top[4],0)];cl=[('lock',*P[i],top[i],0) for i in range(5)]
else:
    fr=[(x,tw) for tw in(0,math.pi/2,math.pi) for x in np.linspace(-3.1,3.1,20)];names=['par1_vevhjul','par1_med_koppling','par2_overhjul','par2_med_koppling','par3_overhjul','par3_sluthjul']
    def gear(k):
        f=pose(*k);return [(n,*P[(j+1)//2],Z[j//2],f[j]) for j,n in enumerate(names)]+[('vev',*P[0],ZA,f[0])]
    bl=[('lock',*P[0],top[0],0)];cl=[('lock',*P[i],top[i],0) for i in range(4)]
def tm(l):
    m=trimesh.Trimesh(M[l[0]].vertices.copy(),M[l[0]].faces);m.apply_transform(trimesh.transformations.rotation_matrix(l[4],[0,0,1]));m.apply_translation(l[1:4]);return m
for nm,ex in(('med brygga',[('brygga_v3',0,0,zb,0)]+bl),('med lock',cl)):
    w={}
    for k in fr:
        L=[('platta_v3',0,0,0,0)]+gear(k)+ex;q=[tm(l) for l in L]
        for i in range(len(q)):
            for j in range(i):
                A,Bb=q[i].bounds,q[j].bounds
                if (A[0]>Bb[1]).any() or (Bb[0]>A[1]).any():continue
                V=trimesh.boolean.intersection([q[i],q[j]],engine='manifold').volume
                if V>1e-3:w[(L[j][0],L[i][0])]=round(max(V,w.get((L[j][0],L[i][0]),0)),3)
    print(nm,'overlapp mm3 (platta mot lock/brygga ar presspassningen)',w)
k=0 if LOBE else (2.2,0)
trimesh.util.concatenate([tm(l) for l in [('platta_v3',0,0,0,0)]+gear(k)+[('brygga_v3',0,0,zb,0)]+bl]).export(W+'/mont.stl')
if LOBE:print('brygga till vevknoppens svep',round(band.distance(Point(P[4]))-47,1))
else:print('brygga till vevens svep',round(band.distance(Point(P[0]))-38,1))
pickle.dump(dict(platta_v3=hull,brygga_v3=band,cap=C((0,0),capr) if capr else None),open(W+'/fp.pkl','wb'))
json.dump([list(map(lambda v:v if isinstance(v,str) else float(v),l)) for l in gear(k)+[('brygga_v3',0,0,zb,0)]+bl],open(W+'/place.json','w'))
for k,s in S.items():cq.exporters.export(s,f'{W}/{k}.step')
