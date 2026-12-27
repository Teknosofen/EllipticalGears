import trimesh,numpy as np,base64,json
names=['platta','par1_vevhjul','par1_med_koppling','par2_overhjul','par2_med_koppling','par3_overhjul','par3_sluthjul','vev','lock']
G={}
for n in names:
    m=trimesh.load(f'../ellips/stl/{n}.stl');m.merge_vertices();m=trimesh.graph.smooth_shade(m,angle=.45)
    v=np.round(m.vertices*200).astype('<i2');f=m.faces.astype('<u2');assert len(v)<65536 and abs(m.vertices*200).max()<32700
    G[n]=[base64.b64encode(v.tobytes()).decode(),base64.b64encode(f.tobytes()).decode()]
d=json.load(open('../ellips/d.json'));D=json.dumps(dict(g=G,a=[x['a'] for x in d['g']],th=d['th']),separators=(',',':'))
h=r'''<title>Monterade ellipser</title>
<meta name="claude:search" content="Vridbar 3D-vy av sex elliptiska kugghjul i tre våningar, monterade på en bottenplatta med vev och lock. Snurra vyn, zooma, låt veven gå, dra isär delarna och ändra vridningen mellan våningarna. Tredimensionell monteringsbild, sprängskiss, unrunda kugghjul.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#8fd0cf,#0f3a40);--ink:light-dark(#10292e,#e6f5f0)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html,body{height:100%}
body{background:var(--bg);color:var(--ink);font:16px/1.45 Outfit,system-ui,sans-serif;overflow-x:clip;display:flex;flex-direction:column;padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px));padding-block:16px}
h1{font-size:clamp(32px,5vw,44px);line-height:1.05;margin:0 0 4px;font-weight:600}p{margin:0;max-width:64ch}
#v{flex:1 1 0;min-height:300px;position:relative}#v canvas{position:absolute;inset:0;display:block;touch-action:none;cursor:grab}
.c{display:flex;flex-wrap:wrap;gap:4px 26px;align-items:center}
button{font:600 16px Outfit,system-ui,sans-serif;min-height:44px;padding:0 22px;border:0;border-radius:22px;background:var(--ink);color:var(--bg);cursor:pointer}
label{display:flex;gap:10px;align-items:center;min-height:44px}input{accent-color:var(--ink);width:130px;height:44px}output{min-width:2.8em;font-weight:600}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
</style>
<h1>Monterade ellipser</h1><p>Dra för att vrida, nyp eller rulla för att zooma. Delarna är desamma som i utskriftsfilen.</p>
<div id="v" role="img" aria-label="Tredimensionell vy av sex elliptiska kugghjul på en bottenplatta med vev"></div>
<div class="c"><button id="p">Pausa</button><button id="u">Rakt uppifrån</button><label for="e">Dra isär <input id="e" type="range" min="0" max="100" value="0"></label><label for="w">Vridning <input id="w" type="range" min="0" max="180" step="30" value="0"><output id="o" for="w">0°</output></label></div>
<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
<script>{
const D=__D__,$=i=>document.getElementById(i),T=D.th,T2=2*Math.PI,psi=[-.42,.62,-.5];
if(!window.THREE)$('v').textContent='3D-vyn kunde inte laddas. Kontrollera uppkopplingen och ladda om sidan.';else{
let P=[[0,0]];D.a.forEach((a,i)=>P.push([P[i][0]+2*a*Math.cos(psi[i]),P[i][1]+2*a*Math.sin(psi[i])]));
const mid=k=>(Math.max(...P.map(p=>p[k]))+Math.min(...P.map(p=>p[k])))/2,mx=mid(0),my=mid(1);P=P.map(p=>[p[0]-mx,p[1]-my]);
const Z=[5.6,10.2,14.8],ZA=19.4,top=[24,14.8,19.4,19.4];
const th=s=>{const k=Math.floor(s),f=(s-k)*360,i=Math.min(359,Math.floor(f));return k*T2+T[i]+(T[i+1]-T[i])*(f-i)};
const inv=t=>{const k=Math.floor(t/T2);t-=k*T2;let l=0,h=360;while(h-l>1){const m=l+h>>1;T[m]<=t?l=m:h=m}return k+(l+(t-T[l])/(T[h]-T[l]))/360};
const pose=(x,tw)=>{const f=[];for(let i=0;i<3;i++){const y=th(.5-inv(x));f.push(psi[i]-x,psi[i]+Math.PI-y);x=y-Math.PI+tw}return f};
const rd=b=>Uint8Array.from(atob(b),c=>c.charCodeAt(0)).buffer,geo={};
for(const n in D.g){const g=new THREE.BufferGeometry(),q=new Int16Array(rd(D.g[n][0]));g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(q,v=>v/200),3));g.setIndex(new THREE.BufferAttribute(new Uint16Array(rd(D.g[n][1])),1));g.computeVertexNormals();geo[n]=g}
const R=new THREE.WebGLRenderer({antialias:true,alpha:true});R.setPixelRatio(Math.min(2,devicePixelRatio));R.outputEncoding=THREE.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;$('v').append(R.domElement);
const S=new THREE.Scene(),W=new THREE.Group();W.rotation.x=-Math.PI/2;S.add(W);
S.add(new THREE.HemisphereLight(0xffffff,0x5c7f86,.62));const L=new THREE.DirectionalLight(0xfff4e0,.72);L.position.set(-70,150,60);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-110,right:110,top:110,bottom:-110,near:20,far:360});L.shadow.bias=-.0006;L.shadow.normalBias=.25;S.add(L);
const parts=[],add=(n,c,p,z,lift,j)=>{const m=new THREE.Mesh(geo[n],new THREE.MeshStandardMaterial({color:new THREE.Color(c).convertSRGBToLinear(),roughness:.55}));m.castShadow=m.receiveShadow=true;m.position.set(p[0],p[1],z);W.add(m);parts.push({m,z,lift,j})};
add('platta','#2b4a52',[0,0],0,0,-1);
['par1_vevhjul','par1_med_koppling','par2_overhjul','par2_med_koppling','par3_overhjul','par3_sluthjul'].forEach((n,j)=>add(n,['#e4472f','#f0725a','#f6c23c','#fbd977','#fff1d6','#ffffff'][j],P[j+1>>1],Z[j>>1],[24,24,40,40,56,56][j],j));
add('vev','#e4472f',P[0],ZA,60,0);P.forEach((p,i)=>add('lock','#2b4a52',p,top[i],[76,60,76,76][i],-1));
const C=new THREE.PerspectiveCamera(32,1,10,1500),O=new THREE.OrbitControls(C,R.domElement);O.enableDamping=true;O.enablePan=false;O.minDistance=90;O.maxDistance=700;O.maxPolarAngle=1.75;O.target.set(-11,10,0);
const dist=()=>Math.max(265,Math.min(660,205/(2*Math.tan(.279)*C.aspect)+45)),view=(x,y,z)=>{const d=dist(),l=Math.hypot(x,y,z);C.position.set(-11+x/l*d,10+y/l*d,z/l*d);O.update()};
let first=true,wd=0;const size=()=>{const w=$('v').clientWidth,h=$('v').clientHeight;if(!w||!h)return;R.setSize(w,h);C.aspect=w/h;C.updateProjectionMatrix();if(first||w!==wd){first=false;wd=w;view(-.35,.85,1)}};
const ro=new ResizeObserver(size);ro.observe($('v'));size();
let a=2.2,run=!matchMedia('(prefers-reduced-motion:reduce)').matches,last=0,tw=0,ex=0;
const lab=()=>$('p').textContent=run?'Pausa':'Starta';lab();$('p').onclick=()=>{run=!run;lab()};
$('u').onclick=()=>view(0,1,.001);$('e').oninput=e=>{const o=ex;ex=e.target.value/100;O.target.y=10+ex*34;C.position.sub(O.target).multiplyScalar((1+.3*ex)/(1+.3*o)).add(O.target)};$('w').oninput=e=>{tw=e.target.value*Math.PI/180;$('o').textContent=e.target.value+'°'};
requestAnimationFrame(function f(t){const dt=Math.min(.05,(t-last)/1e3);last=t;if(run)a+=dt*.7;const q=pose(a,tw);for(const p of parts){p.m.position.z=p.z+p.lift*ex;if(p.j>=0)p.m.rotation.z=q[p.j]}O.update();R.render(S,C);requestAnimationFrame(f)});
}}</script>'''
open('monterad.html','w').write(h.replace('__D__',D))
