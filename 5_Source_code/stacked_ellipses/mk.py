h=r'''<title>Staplade ellipser</title>
<meta name="claude:search" content="Rörlig skiss av sex äkta elliptiska kugghjul i tre par, staplade på gemensamma axlar. Dra i det största hjulet, ändra vridningen mellan de staplade hjulen och se på en kurva hur det sista hjulet rusar och nästan stannar. Färgstark mekanisk leksak, unrunda kugghjul, noncircular gears.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#8fd0cf,#0f3a40);--ink:light-dark(#10292e,#e6f5f0)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 Outfit,system-ui,sans-serif;overflow-x:clip;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px));padding-block:20px 32px}
main{max-width:1000px;margin:auto}h1{font-size:clamp(32px,5vw,46px);line-height:1.05;margin:0 0 6px;font-weight:600}h2{font-size:20px;margin:14px 0 2px}p{margin:0;max-width:64ch}
#s{display:block;width:100%;max-height:56vh}#g0{cursor:grab;touch-action:none}
.c{display:flex;flex-wrap:wrap;gap:4px 28px;align-items:center}
button{font:600 16px Outfit,system-ui,sans-serif;min-height:44px;padding:0 22px;border:0;border-radius:22px;background:var(--ink);color:var(--bg);cursor:pointer}
label{display:flex;gap:10px;align-items:center;min-height:44px}input{accent-color:var(--ink);width:150px;height:44px}output{min-width:3em;font-weight:600}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}#k{display:block;width:100%;height:150px;margin-top:6px}
</style>
<main><h1>Ellipser i tre våningar</h1><p>Varje ellips griper bara i sin tvilling. Hjul som sitter på samma axel snurrar ihop. Dra i det största hjulet, som går jämnt.</p>
<svg id="s" role="img" aria-label="Tre par elliptiska kugghjul staplade på gemensamma axlar"></svg>
<div class="c"><button id="p">Pausa</button><label for="v">Fart <input id="v" type="range" min="1" max="24" value="7"></label><label for="w">Vridning mellan våningarna <input id="w" type="range" min="0" max="180" step="5" value="0"><output id="o" for="w"></output></label></div>
<h2>Sista hjulets fart under ett varv</h2><p id="m"></p><svg id="k" role="img" aria-label="Kurva över sista hjulets fart"></svg></main>
<script>{
const D=__D__,$=i=>document.getElementById(i),T=D.th,T2=2*Math.PI,q=p=>'M'+p.map(a=>a[0]+' '+-a[1]).join('L')+'Z';
const psi=[-.42,.62,-.5],P=[[0,0]];D.g.forEach((g,i)=>P.push([P[i][0]+2*g.a*Math.cos(psi[i]),P[i][1]+2*g.a*Math.sin(psi[i])]));
const C=[['#e4472f','#f0725a'],['#f6c23c','#fbd977'],['#fff6e2','#ffffff']],ax=(p,r,f)=>`<circle cx="${p[0]}" cy="${-p[1]}" r="${r}" fill="${f}"/>`;
const x0=-38,x1=P[3][0]+30,ys=P.map(p=>-p[1]),y0=Math.min(...ys)-36,y1=Math.max(...ys)+36;$('s').setAttribute('viewBox',`${x0} ${y0} ${x1-x0} ${y1-y0}`);
const oth=i=>D.g[i].a*.8;
$('s').innerHTML=P.map(p=>ax([p[0]+1,p[1]-1],5,'#10292e')).join('')+[0,1,2,3,4,5].map(j=>{const i=j>>1,d=q(D.g[i].pts),z=2+i*.8;return `<g id="g${j}"><path class="r" d="${d}" fill="#000" opacity=".25" data-z="${z}"/><g class="r" data-z="0"><path d="${d}" fill="${C[i][j%2]}" stroke="#10292e" stroke-width=".5"/>${ax([oth(i),0],3.2,'#10292e')}</g></g>`}).join('')+P.map(p=>ax(p,3.6,'#10292e')+ax(p,1.4,'#8fd0cf')).join('');
const E=[0,1,2,3,4,5].map(j=>[...$('g'+j).querySelectorAll('.r')]);
const th=s=>{const k=Math.floor(s),f=(s-k)*360,i=Math.min(359,Math.floor(f));return k*T2+T[i]+(T[i+1]-T[i])*(f-i)};
const inv=t=>{const k=Math.floor(t/T2);t-=k*T2;let l=0,h=360;while(h-l>1){const m=l+h>>1;T[m]<=t?l=m:h=m}return k+(l+(t-T[l])/(T[h]-T[l]))/360};
let tw=0;
// x = kroppsvinkel vid kontaktpunkten; vaxlar riktning i varje par
function pose(x){const f=[];for(let i=0;i<3;i++){const s=inv(x),y=th(.5-s);f.push(psi[i]-x,psi[i]+Math.PI-y);x=Math.PI-y+(i<2?0:0);x=-x+(i%1);x=-(Math.PI-y)+tw*(i<2?1:0)}return f}
// farten hos ett par ar r/(2a-r)
const E0=.4,sp=x=>{const r=(1-E0*E0)/(1-E0*Math.cos(x));return r/(2-r)};
function speed(x){let v=1;for(let i=0;i<3;i++){v*=sp(x);const y=th(.5-inv(x));x=-(Math.PI-y)+tw}return v}
let a=2.2,run=!matchMedia('(prefers-reduced-motion:reduce)').matches,last=0,drag=null,Y=null,W=0;
function curve(){const k=$('k');W=k.clientWidth;const n=720,v=[];for(let i=0;i<=n;i++)v.push(speed(i/n*T2-Math.PI));const M=Math.max(...v),m=Math.min(...v);Y=u=>132-u/13*122;
k.setAttribute('viewBox',`0 0 ${W} 150`);k.innerHTML=`<path d="M0 ${Y(1)}H${W}" stroke="var(--ink)" stroke-dasharray="4 5" opacity=".6"/><path d="M${v.map((u,i)=>(i/n*W).toFixed(1)+' '+Y(u).toFixed(1)).join('L')}" fill="none" stroke="var(--ink)" stroke-width="3"/><text x="2" y="${Y(1)-8}" fill="var(--ink)" font-size="14">Samma fart som det första</text><circle id="t" r="8" fill="#e4472f" stroke="var(--ink)" stroke-width="2"/>`;
const f=(u,d)=>u.toFixed(d).replace('.',',');$('m').textContent=`Som snabbast ${f(M,1)} gånger det första hjulets fart, som långsammast ${f(m,2)}.`;$('o').textContent=tw?Math.round(tw*180/Math.PI)+'°':'0°'}
function draw(){pose(a).forEach((t,j)=>{const p=P[(j+1)>>1];E[j].forEach(e=>{const z=+e.dataset.z;e.setAttribute('transform',`translate(${p[0]+z*.8} ${-p[1]+z}) rotate(${-t*180/Math.PI})`)})});const u=((a+Math.PI)%T2+T2)%T2/T2,c=$('t');c.setAttribute('cx',u*W);c.setAttribute('cy',Y(speed(a)))}
const lab=()=>$('p').textContent=run?'Pausa':'Starta';lab();$('p').onclick=()=>{run=!run;lab()};
$('w').oninput=e=>{tw=e.target.value*Math.PI/180;curve();draw()};
const ang=e=>{const p=new DOMPoint(e.clientX,e.clientY).matrixTransform($('s').getScreenCTM().inverse());return Math.atan2(-p.y,p.x)};
const g=$('g0');g.onpointerdown=e=>{drag=ang(e);g.setPointerCapture(e.pointerId)};
g.onpointermove=e=>{if(drag===null)return;const n=ang(e),z=n-drag;a-=Math.atan2(Math.sin(z),Math.cos(z));drag=n;draw()};g.onpointerup=g.onpointercancel=()=>drag=null;
curve();draw();const ro=new ResizeObserver(()=>{if($('k').clientWidth!==W){curve();draw()}});ro.observe($('k'));
window.__t={pose,speed,set:x=>tw=x};
requestAnimationFrame(function f(t){const dt=Math.min(.05,(t-last)/1e3);last=t;if(run&&drag===null){a+=dt*$('v').value/60*T2;draw()}requestAnimationFrame(f)});
}</script>'''
h=h.replace("x=Math.PI-y+(i<2?0:0);x=-x+(i%1);x=-(Math.PI-y)+tw*(i<2?1:0)","x=y-Math.PI+tw").replace("x=-(Math.PI-y)+tw}","x=y-Math.PI+tw}")
open('staplade.html','w').write(h.replace('__D__',open('d.json').read()))
