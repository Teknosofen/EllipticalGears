import json
g=json.load(open('geo.json'))
for G in g['gears']:
    for k in('ext',):G[k]=[[round(x,1+1),round(y,2)] for x,y in G[k]]
h=r'''<title>Elliptiska kugghjul</title>
<meta name="claude:search" content="Rörlig skiss av fem hopkopplade elliptiska kugghjul med en till fem lober, monterade på en öppen bottenplatta. Dra i det stora hjulet eller låt det gå själv och se hur mycket fortare de mindre hjulen snurrar i varje ögonblick. Färgstark mekanisk leksak, unrunda kugghjul, noncircular gears.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f7c948,#2a2140);--ink:light-dark(#241a3a,#fbeecb);--pl:light-dark(#241a3a,#0f0a1c)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 Outfit,system-ui,sans-serif;overflow-x:clip;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px));padding-block:20px 32px}
main{max-width:1000px;margin:auto}h1{font-size:clamp(32px,5vw,46px);line-height:1.05;margin:0 0 6px;font-weight:600}p{margin:0;max-width:62ch}
#s{display:block;width:100%;max-height:66vh;touch-action:pan-y}#g5{cursor:grab;touch-action:none}
.c{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;margin:4px 0 20px}
button{font:600 16px Outfit,system-ui,sans-serif;min-height:44px;padding:0 22px;border:0;border-radius:22px;background:var(--ink);color:var(--bg);cursor:pointer}
label{display:flex;gap:10px;align-items:center;min-height:44px}input{accent-color:var(--ink);width:150px;height:44px}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.r{display:grid;grid-template-columns:5.5em minmax(0,1fr) 3.6em;gap:10px;align-items:center;padding:3px 0}.r i{display:block;height:16px;border-radius:8px}.r b{text-align:right;font-variant-numeric:tabular-nums}
h2{font-size:20px;margin:0 0 6px}
</style>
<main><h1>Fem hjul som andas</h1><p>Dra i det stora hjulet eller låt det gå. Det snurrar jämnt, men de andra rusar och kryper.</p>
<svg id="s" role="img" aria-label="Fem hopkopplade elliptiska kugghjul i rörelse"></svg>
<div class="c"><button id="p">Pausa</button><label for="v">Fart <input id="v" type="range" min="1" max="30" value="9"></label></div>
<h2>Fart just nu, jämfört med det stora hjulet</h2><div id="b"></div></main>
<script>{
const D=__D__,C=['#e2482d','#1f8a8c','#f4f0e4','#ef7fa6','#4a5fd0'],$=i=>document.getElementById(i),X=[...'12345'].map(n=>+n);
const d=q=>'M'+q.map(p=>p[0]+' '+-p[1]).join('L')+'Z',N=D.ph.length-1,P=D.P;
$('s').setAttribute('viewBox','-126 -98 232 206');
const ax=(p,r,f)=>`<circle cx="${p[0]}" cy="${-p[1]}" r="${r}" fill="${f}"/>`;
$('s').innerHTML=`<path d="${d(D.hull)}" fill="var(--pl)"/>`+D.gears.map((G,i)=>{const A=d(G.ext)+G.holes.map(d).join('');return `<g id="g${i+1}"><path d="${A}" fill="#000" opacity=".22" class="sh"/><g class="t"><path d="${A}" fill="${C[i]}" fill-rule="evenodd" stroke="#241a3a" stroke-width=".5"/><path d="${G.marks.map(d).join('')}" fill="#241a3a"/>${i==4?ax([41,0],6,'#2c3a94')+ax([41,0],4.6,'#8d9cf5'):''}</g></g>`}).join('')+P.map(p=>ax(p,4.8,'#241a3a')+ax(p,1.8,'#f7c948')).join('');
$('b').innerHTML=X.slice(0,4).map((n,i)=>`<div class="r"><span>${n} ${n>1?'lober':'lob'}</span><i id="i${i}" style="background:${C[i]}"></i><b id="n${i}"></b></div>`).join('');
const dir=Math.sign(D.ph[N][4]-D.ph[0][4]),per=Math.abs(D.ph[N][4]-D.ph[0][4]);
function pose(a){let k=Math.floor(a/per),x=a-k*per,l=0,h=N;while(h-l>1){const m=l+h>>1;Math.abs(D.ph[m][4]-D.ph[0][4])<=x?l=m:h=m}
const A=D.ph[l],B=D.ph[h],f=(x-Math.abs(A[4]-D.ph[0][4]))/Math.abs(B[4]-A[4]);return A.map((v,i)=>({t:v+(B[i]-v)*f+k*(D.ph[N][i]-D.ph[0][i]),w:Math.abs((B[i]-v)/(B[4]-A[4]))}))}
let a=0,run=!matchMedia('(prefers-reduced-motion:reduce)').matches,last=0,drag=null;const E=X.map(n=>({t:$('g'+n).querySelector('.t'),s:$('g'+n).querySelector('.sh')}));
function draw(){pose(a).forEach((o,i)=>{const p=P[i],r=`rotate(${-o.t*180/Math.PI})`;E[i].t.setAttribute('transform',`translate(${p[0]} ${-p[1]})${r}`);E[i].s.setAttribute('transform',`translate(${p[0]+1.8} ${-p[1]+2.4})${r}`);if(i<4){$('i'+i).style.width=o.w/11.4*100+'%';$('n'+i).textContent=o.w.toFixed(1).replace('.',',')+'×'}})}
const lab=()=>$('p').textContent=run?'Pausa':'Starta';lab();$('p').onclick=()=>{run=!run;lab()};
const ang=e=>{const q=new DOMPoint(e.clientX,e.clientY).matrixTransform($('s').getScreenCTM().inverse());return Math.atan2(-q.y-P[4][1],q.x-P[4][0])};
$('g5').onpointerdown=e=>{drag=ang(e);$('g5').setPointerCapture(e.pointerId)};
$('g5').onpointermove=e=>{if(drag===null)return;const n=ang(e);let z=n-drag;z=Math.atan2(Math.sin(z),Math.cos(z));a+=z*dir;drag=n;draw()};
$('g5').onpointerup=$('g5').onpointercancel=()=>drag=null;
draw();requestAnimationFrame(function f(t){const dt=Math.min(.05,(t-last)/1e3);last=t;if(run&&drag===null){a+=dt*$('v').value/60*2*Math.PI;draw()}requestAnimationFrame(f)});
}</script>'''
open('skiss.html','w').write(h.replace('__D__',json.dumps(g,separators=(',',':'))))
