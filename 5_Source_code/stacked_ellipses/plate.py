import pickle,json,math,trimesh
from shapely.affinity import rotate,translate
F=pickle.load(open('fp.pkl','rb'));r=json.load(open('pack1.json'));M=[];S=[]
for n,a,x,y in r:
    m=trimesh.load(f'stl/{n}.stl');m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(a),[0,0,1]));m.apply_translation([x,y,0]);M.append(m);S.append(translate(rotate(F[n],a,origin=(0,0)),x,y))
print(len(r),'minsta avstånd',min(S[i].distance(S[j]) for i in range(len(S)) for j in range(i)))
m=trimesh.util.concatenate(M);print(m.bounds);m.export('staplade_ellipser_utskriftsplat.stl')
