import trimesh,json,math,subprocess,re
for d,pre,plate,out in(('lobe','kugghjul_MK35_PLA_0.2mm','platta','ellipskugghjul_utskriftsplat'),('stack','staplade_ellipser_MK35_PLA_0.2mm','platta','staplade_ellipser_utskriftsplat')):
    r=json.load(open(d+'/pack1.json'))
    for only in(0,1):
        M=[]
        for n,a,x,y in r:
            if only and n==plate:continue
            m=trimesh.load(f'{d}/stl/{n}.stl');m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(a),[0,0,1]));m.apply_translation([x,y,0]);M.append(m)
        s='_utan_platta' if only else '';f=f'{d}/{out}{s}.stl';m=trimesh.util.concatenate(M);m.export(f)
        for b,ext in((0,'gcode'),(1,'bgcode')):
            q=subprocess.run(['prusa-slicer','--load','lobe/mk35.ini','--dont-arrange','--export-gcode',f'--binary-gcode={b}','--output',f'{d}/{pre}{s}.{ext}',f],capture_output=True,text=True);assert 'exported' in q.stdout,q.stdout+q.stderr
        g=open(f'{d}/{pre}{s}.gcode').read();print(f,m.bounds.round(1).tolist(),re.findall(r'; estimated printing time \(normal mode\) = .*|; filament used \[g\] = .*',g))
