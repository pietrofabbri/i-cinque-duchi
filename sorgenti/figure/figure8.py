"""La figura nuova del film prima della tappa 1-8: Alfonso I d'Este.
Volto, barba, veste rossa, pelliccia scura e maniche dorate vengono dal ritratto della Fondazione Bemberg di Tolosa, legato a Tiziano, dove appoggia la mano su un cannone.
python3 figure8.py scrive figure.pkl e volti.png con borso, paggio, alfonso nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
def pelo_(P,r,seme=0,piatto=.62):   # pelliccia a ciuffi larghi: resta leggibile anche alleggerita
    P=np.asarray(P,float);s=np.r_[0,np.cumsum(ln(np.diff(P,axis=0)))];m=int(s[-1]/.02)+2;q=np.linspace(0,s[-1],m);P=np.stack([np.interp(q,s,P[:,i]) for i in range(3)],-1);v,t=tubo(P,r,28);n=normali(v,t);a=v[:,0]*38+3*np.sin(v[:,1]*23+seme);b=v[:,1]*46+4*np.sin(v[:,0]*31+seme*2)
    return v+n*(r*(.20*np.abs(np.sin(a)*np.sin(b))+.16*np.abs(np.sin(b*.53+v[:,2]*20+seme))-.10))[:,None],t
def alfonso():
    F=Fig();O=V(0,2.47,.03);cp='#4d4038';ba='#6b5a4a';ro='#8f2430';pe='#3a2a22';og='#b98d3a'
    testa_vera(F,tuple(O),'alfonso','alfonso-bemberg.jpg',cp,'#4a3826',carne='#dba985',taglio='corto',collo=.09,largo=.140,uniforme=.45,luce=.55)
    F.add('ciuffo',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:np.maximum(ell(p,(0,.215,.06),(.215,.135,.215)),(.172-.35*p[...,0]**2+.006*np.sin(p[...,0]*75))-p[...,1])+.005*np.sin(p[...,0]*120+5*np.sin(p[...,2]*20)),(-.28,.08,-.2),(.28,.40,.32),.0092))),cp,'pelo','testa')
    def bb(p):   # barba piena, corta, piu' chiara sul mento
        y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.215,.10),(.212,.150,.180));d=su(d,cap(p,(0,-.26,.18),(0,-.345,.17),.115,.075),.07);d=su(d,cap(q,(.012,-.098,.300),(.112,-.155,.232),.022,.013),.02);d=ss(d,ell(p,(0,-.146,.305),(.056,.016,.07)),.015);d=np.maximum(d,y+.072);d=np.maximum(d,-(p[...,2]-.02)-.1);return d+.006*np.sin(p[...,0]*95+4*np.sin(y*21))+.003*np.sin(p[...,0]*210+y*37)
    v,t=mesh(bb,(-.30,-.50,-.12),(.30,-.05,.40),.0092);k=np.clip((-v[:,1]-.20)*7,0,1)[:,None]*np.clip((v[:,2]-.10)*6,0,1)[:,None];F.add('barba',(v+O,t),hx(ba)*(1-k)+hx('#8f7f6b')*k,'pelo','testa')
    for s in(-1,1):F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.042,.080,.272),(s*.152,.088,.220),.016,.007)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.18),(max(s*.02,s*.18),.13,.31),.005))),'#3a2c24','pelo','testa')
    F.add('colletto',mesh(lambda p:np.maximum(np.maximum(ell(p,(0,2.05,.02),(.215,.105,.205)),-ell(p,(0,2.10,.02),(.175,.15,.165))),-(p[...,1]-1.99)),(-.3,1.92,-.25),(.3,2.18,.3),.0095),'#efe7d6','lino','corpo')
    v,uv=veste([(2.03,.19,0),(1.94,.36,0),(1.82,.45,.01),(1.6,.46,.02),(1.38,.42,.03),(1.28,.43,.07),(1.0,.53,.13),(.74,.57,.17)],18,seme=51,nv=130,nu=300,sz=.88);F.add('veste',v,ro,'broccato','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('cintura',tubo(np.stack([.435*np.sin(u),1.34-.03*np.cos(u),.435*.9*np.cos(u)],-1),.026,8),'#2a1a16','cuoio');F.add('fibbia',tubo([(np.sin(a)*.05,1.31+np.cos(a)*.05,.415) for a in np.linspace(0,6.283,20)],.012),'#c9b070','oro')
    # sopravveste con la pelliccia: due bande davanti e il bavero attorno al collo
    for s in(-1,1):
        yy=np.linspace(1.98,.30,54);x=np.linspace(0,1,9);R=np.interp(yy,[.3,.74,1.0,1.28,1.6,1.82,1.98],[.72,.66,.62,.54,.52,.50,.36]);ce=np.interp(yy,[.3,1.3,1.75,1.98],[.20,.17,.15,.13]);la=np.interp(yy,[.3,1.3,1.8,1.98],[.40,.30,.30,.17]);S=np.stack([np.stack([s*np.minimum(c+x*l,r*.98),np.full(9,y),np.sqrt(np.maximum(.004,r*r-np.minimum(c+x*l,r*.98)**2))*.90+.015],-1) for y,r,c,l in zip(yy,R,ce,la)]);vv,tt=griglia(S,False);tt=tt if s<0 else tt[:,::-1];F.add('banda_'+('s' if s<0 else 'd'),unisci((vv,tt),(vv-V(0,0,.02),tt[:,::-1])),'#5e1a24','lino','corpo');F.add('pelo_'+('s' if s<0 else 'd'),pelo_(np.stack([s*ce,yy,np.sqrt(np.maximum(.004,R**2-ce**2))*.90+.03],-1),.098,s+5),pe,'pelo','corpo')
    w=np.linspace(-2.35,2.35,60);F.add('bavero',pelo_(np.stack([.30*np.sin(w+np.pi),1.985+.05*np.cos(w)-0.0*w,-.02+.26*np.cos(w+np.pi)],-1),.098,8),pe,'pelo','corpo')
    v2,uv2=veste([(1.95,.36,0),(1.80,.475,.0),(1.4,.50,.03),(1.0,.60,.07),(.30,.70,.12)],12,seme=52,nv=80,nu=300,sz=.9);n=v2[0];a=np.arctan2(n[:,0],n[:,2]);ok=np.abs(a)>1.0;t=v2[1][ok[v2[1]].all(1)];F.add('dietro',(n,t),'#5e1a24','lino','corpo',uv2)
    for s in(-1,1):braccio(F,s,(s*.38,1.92,0),(s*.57,1.52,.06),(s*.44,1.24,.34),r=(.185,.165,.115),col=ro if s<0 else ro,mat='broccato',polso=(og,'oro'),seme=s+101,manica=1.15,presa=.15,ms=1.08,carne='#d8a582')
    for s in(-1,1):   # calze
        F.add('calza_'+('s' if s<0 else 'd'),tubo([(s*.2,.86,.0),(s*.2,.45,.01),(s*.2,.12,-.01)],np.array([.17,.135,.085]),16),'#5e1a24','lino','piede_'+('s' if s<0 else 'd'));F.piv['piede_'+('s' if s<0 else 'd')]=V(s*.2,0,0)
    scarpe(F,'#2a1a16');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
