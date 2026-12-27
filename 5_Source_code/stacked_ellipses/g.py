import subprocess,json,sys,math
src=open('/home/claude/gears/core.py').read()
out=[]
for N in(31,27,23):
    ns={};exec(src.replace('N=15',f'N={N}'),ns);np=ns['np']
    D=ns['make'](1);R=ns['R'][1];L=ns['L'];TH=ns['TH'][1];S=ns['S']
    from shapely.affinity import rotate,translate
    mx=0;gp=[]
    for s in np.linspace(0,L,120,endpoint=False):
        A=rotate(D,-float(ns['theta'](1,s)),origin=(0,0),use_radians=True)
        B=translate(rotate(D,math.pi-float(ns['theta'](1,L/2-s)),origin=(0,0),use_radians=True),2*R,0)
        mx=max(mx,A.intersection(B).area);gp.append(A.distance(B))
    a=ns['a'];e=ns['E'];sweep=max(math.hypot(x,y) for x,y in D.exterior.coords)
    print(N,'a',a,'overlapp',mx,'gap',min(gp),max(gp),'svep',sweep,'D',2*a)
    out.append(dict(a=round(a,3),pts=[[round(x,2),round(y,2)] for x,y in D.exterior.simplify(.02).coords[:-1]]))
json.dump(dict(g=out,th=[round(float(np.interp(L*i/360,S,TH)),5) for i in range(361)]),open('d.json','w'),separators=(',',':'))
