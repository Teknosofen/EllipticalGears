import json,math,pickle,cadquery as cq
exec(open('build.py').read().split("rd=lambda")[0].replace("m.export(","(lambda *_:0)("))
def wp(poly,h,z=0):
    s=None
    f=lambda ring:cq.Workplane('XY',origin=(0,0,z)).polyline([(float(x),float(y)) for x,y in ring.simplify(.012).coords[:-1]]).close().extrude(h)
    s=f(poly.exterior)
    for i in poly.interiors:s=s.cut(f(i))
    return s
cy=lambda x,y,r1,r2,h,z:cq.Workplane(obj=cq.Solid.makeCone(r1,r2,h,cq.Vector(x,y,z)) if r1!=r2 else cq.Solid.makeCylinder(r1,h,cq.Vector(x,y,z)))
S={}
for n in F:
    s=wp(Polygon(F[n].exterior,[i for i in F[n].interiors if Polygon(i).distance(Point(0,0))>1]),H).cut(cy(0,0,BORE/2,BORE/2,H+2,-1))
    for q in polys(marks(n)):s=s.cut(wp(q,2,H-.8))
    if n==5:
        for c in((6,4.2,5,H-.01),(4.2,4.8,15,H+4.9),(4.8,3.6,1.5,H+19.8)):s=s.union(cy(41,0,*c))
    S[f'hjul_{n}']=s
p=wp(translate(hull,*-off),T); Q=P-off
for x,y in Q.tolist():
    for c in((4.4,4.1,BOSS+.01,T-.01),(2.5,2.5,top-T-BOSS+.5,T+BOSS-.5),(1.8,1.8,4.4,top-.01),(1.8,1.4,.6,top+4.38)):p=p.union(cy(x,y,*c))
for q in scr:
    x,y=[float(v) for v in (np.array(q)-off)];p=p.cut(cy(x,y,2.2,2.2,T+2,-1)).cut(cy(x,y,2.2,4.4,2.21,T-2.2))
S['platta']=p
S['lock']=cq.Workplane('XY').circle(4.8).extrude(4).cut(cq.Workplane('XY').polygon(6,af/math.cos(math.pi/6)).extrude(4))
for k,s in S.items():
    v=s.val().Volume(); print(k,s.val().isValid(),s.solids().size(),round(v/1000,2),'stl',round(mesh[k].volume/1000,2))
ph=chain(order,ang,0.0);A=cq.Assembly(name='ellipskugghjul');cols=['#e2572b','#e9a13a','#d9c23c','#4c9a8a','#2f5f8a']
A.add(S['platta'],name='platta',color=cq.Color(.25,.25,.28))
from OCP.Quantity import Quantity_Color
for i,n in enumerate(order):
    h=cols[i];c=cq.Color(*[int(h[j:j+2],16)/255 for j in(1,3,5)]);x,y=Q[i].tolist()
    A.add(S[f'hjul_{n}'],name=f'hjul_{n}',color=c,loc=cq.Location(cq.Vector(x,y,T+BOSS),cq.Vector(0,0,1),math.degrees(ph[i])))
    A.add(S['lock'],name=f'lock_{n}',loc=cq.Location(cq.Vector(x,y,top)))
A.export('ellipskugghjul_montering.step')
r=cq.importers.importStep('ellipskugghjul_montering.step');print('aterlast',r.solids().size(),r.val().BoundingBox().zmax)
