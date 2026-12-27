import sys,json,math;sys.path.insert(0,'/home/claude/gears')
from core import *
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans'})
A,B,K='#c23b22','#1f6f78','#222222'
rt=lambda p,f,c:p@np.array([[math.cos(f),math.sin(f)],[-math.sin(f),math.cos(f)]])+c
ss=np.linspace(0,L,600);D=2*a;num=lambda x:f'{x:.1f}'.replace('.',',')
f,ax=plt.subplots(1,3,figsize=(10,3.5))
for q,s0 in zip(ax,(0,L*.27,L*.5)):
    p1=rt(pitch(1,ss),-float(theta(1,s0)),[0,0]);p2=rt(pitch(1,ss),math.pi-float(theta(1,L/2-s0)),[D,0]);r=R[1]+float(g(s0))
    q.fill(*p1.T,color=A,alpha=.25);q.plot(*p1.T,color=A);q.fill(*p2.T,color=B,alpha=.25);q.plot(*p2.T,color=B)
    q.plot([0,r],[0,0],color=A,lw=3);q.plot([r,D],[0,0],color=B,lw=3);q.plot([0,D],[0,0],'o',color=K,ms=7);q.plot(r,0,'o',mfc='w',mec=K,ms=7)
    q.set_xlim(-18,42);q.set_ylim(-31,19);q.set_aspect('equal');q.axis('off');q.text(12,-30,f'{num(r)} + {num(D-r)} = {num(D)} mm\nfart {num(r/(D-r))} ×',ha='center')
plt.tight_layout();plt.savefig('f1.png',dpi=200);plt.close()
f,q=plt.subplots(figsize=(6,3.9));C,rc=cutter();G=make(1)
for x in np.arange(0,L,L/14):
    p=pitch(1,x);d=pitch(1,x+.01)-pitch(1,x-.01);d/=np.hypot(*d);n=np.array([d[1],-d[0]])
    c=translate(rotate(C,math.atan2(-n[1],-n[0])+x/rc,origin=(0,0),use_radians=True),*(p+rc*n));q.plot(*c.exterior.xy,color='#999',lw=.6)
q.fill(*G.exterior.xy,color=A,alpha=.35);q.plot(*G.exterior.xy,color=A,lw=1.6);q.plot(*pitch(1,ss).T,'--',color=K,lw=1);q.plot(0,0,'o',color=K)
q.set_aspect('equal');q.axis('off');q.set_xlim(-26,34);q.set_ylim(-20,20);plt.tight_layout();plt.savefig('f2.png',dpi=200);plt.close()
g1=json.load(open('/home/claude/gears/geo.json'));f,q=plt.subplots(figsize=(6.6,4.9))
cs=[A,B,'#8a7a3c','#b0557a','#4a5fa8']
for i,G in enumerate(g1['gears']):
    n=i+1;P=np.array(g1['P'][i]);t=g1['ph'][40][i];e=np.array(G['ext']+G['ext'][:1]);e=rt(e,t,P);q.fill(*e.T,color=cs[i],alpha=.25);q.plot(*e.T,color=cs[i],lw=1)
    w=rt(pitch(n,np.linspace(0,n*L,1500)),t,P);q.plot(*w.T,'--',color=K,lw=.8);q.plot(*P,'o',color=K);q.text(P[0]+(3 if n>1 else -5),P[1]+(3 if n>1 else 2),str(n),fontsize=14,weight='bold')
q.set_aspect('equal');q.axis('off');plt.tight_layout();plt.savefig('f3.png',dpi=200);plt.close()
T1=TH[1]/1;thx=lambda s:float(theta(1,s));inv=lambda t:(math.floor(t/2/math.pi)+float(np.interp(t%(2*math.pi),T1,S/L)))*L
def sp(x,tw):
    v=1
    for i in range(3):
        s=inv(x);r=R[1]+float(g(s));v*=r/(D-r);x=thx(L/2-s)-math.pi+tw
    return v
f,q=plt.subplots(figsize=(7.4,3.4));X=np.linspace(-math.pi,math.pi,721)
for tw,c,l in((0,A,'0°'),(90,'#8a7a3c','90°'),(180,B,'180°')):
    y=[sp(x,math.radians(tw)) for x in X];print(tw,max(y),min(y));q.plot(np.linspace(0,360,721),y,color=c,lw=2.2,label='Vridning '+l)
q.set_yscale('log');q.set_yticks([.1,.25,.5,1,2,5,10],['0,1','0,25','0,5','1','2','5','10']);q.minorticks_off();q.set_xticks(range(0,361,90));q.set_xlabel('Första hjulets vinkel (grader)');q.set_ylabel('Sista hjulets fart (×)');q.grid(alpha=.3);q.legend(frameon=False,loc='upper right');[q.spines[k].set_visible(False) for k in('top','right')]
plt.tight_layout();plt.savefig('f4.png',dpi=200)
