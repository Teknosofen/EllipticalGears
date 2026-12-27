import pickle,math,trimesh,subprocess,re,numpy as np
from shapely.affinity import rotate,translate,scale
from shapely.geometry import box
OUT={'lobe':'ellipskugghjul_v3_platta_brygga','stack':'staplade_ellipser_v3_platta_brygga'}
for w in('lobe','stack'):
    F=pickle.load(open(w+'/fp.pkl','rb'));p=F['platta_v3'];b=scale(F['brygga_v3'],1,-1,origin=(0,0));best=None
    bed=box(5,5,245,205)
    for ap in range(0,180,10):
        q=rotate(p,ap,origin=(0,0));x0,y0,x1,y1=q.bounds
        if x1-x0>240 or y1-y0>200:continue
        for px,py in((5-x0,5-y0),(5-x0,205-y1)):
            Q=translate(q,px,py)
            for ab in range(0,360,15):
                r=rotate(b,ab,origin=(0,0));u=r.bounds
                for X in np.arange(5-u[0],245-u[2]+.1,8):
                    for Y in np.arange(5-u[1],205-u[3]+.1,8):
                        d=translate(r,X,Y).distance(Q)
                        if d>4 and (best is None or min(d,8)>best[0]):best=(min(d,8),ap,px,py,ab,X,Y)
        if best and best[0]>=8:break
    print(w,best);d,ap,px,py,ab,X,Y=best
    def L(n,a,x,y,flip=0):
        m=trimesh.load(f'{w}/{n}.stl')
        if flip:m.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[1,0,0]))
        m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(a),[0,0,1]));m.apply_translation([x,y,-m.bounds[0][2]]);return m
    M=[L('platta_v3',ap,px,py),L('brygga_v3',ab,X,Y,1)]
    if F['cap'] is not None:
        used=translate(rotate(p,ap,origin=(0,0)),px,py).union(translate(rotate(b,ab,origin=(0,0)),X,Y))
        c=max(((translate(F['cap'],x,y).distance(used),x,y) for x in range(16,235,4) for y in range(16,195,4)));print('lock',c);M.append(L('lock_stort_v3',0,c[1],c[2]))
    m=trimesh.util.concatenate(M);f=f'{w}/{OUT[w]}.stl';m.export(f);print(m.bounds.round(1).tolist())
    for bi,e in((0,'gcode'),(1,'bgcode')):
        r=subprocess.run(['prusa-slicer','--load','/home/claude/v2/lobe/mk35.ini','--perimeters','6','--dont-arrange','--export-gcode',f'--binary-gcode={bi}','--output',f'{w}/{OUT[w]}_MK35_PLA_0.2mm.{e}',f],capture_output=True,text=True);assert 'exported' in r.stdout,r.stdout+r.stderr
        if not bi:print(re.findall('(?i).*(?:warn|stabil|bridg|support).*',r.stdout+r.stderr))
    g=open(f'{w}/{OUT[w]}_MK35_PLA_0.2mm.gcode').read();print(re.findall(r'; estimated printing time \(normal mode\) = .*|; filament used \[g\] = .*|; perimeters = .*',g))
    print(subprocess.run(['prusa-slicer','--info',f],capture_output=True,text=True).stdout.count('manifold = yes'))
