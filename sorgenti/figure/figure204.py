"""La figura nuova del film prima della tappa 2-4: Cassiodoro.
Volto, berretto a punta, riccioli, barba lunga e mantello dalla miniatura dei Gesta Theodorici (1176-1177, Leida). E' un ritratto immaginato sei secoli dopo: un ritratto dal vero non c'e'. La barba qui e' grigia, perche' nel film e' vecchio.
python3 figure204.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, cassiodoro nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure23 import barba
from figure202 import PR
def cassiodoro():
    F=Fig();O=V(0,2.47,.03);ca='#e2b492';cp='#a59a8c';bi='#efe4cc';ro='#a8452f'
    testa_vera(F,tuple(O),'cassiodoro','cassiodoro-gesta.jpg',cp,'#4a3a2a',carne=ca,taglio='corto',collo=.06,largo=.118,uniforme=.93,luce=.4);barba(F,O,cp,giu=.70,largo=.170)
    def punta(p):   # la barba lunga e a punta della miniatura
        t=np.clip((-.24-p[...,1])/.46,0,1);d=np.sqrt(p[...,0]**2+((p[...,2]-(.20+.05*t))/.62)**2)-(.135*(1-t)**.75+.012);d=np.maximum(d,p[...,1]+.22);d=np.maximum(d,-.70-p[...,1]);return d+.010*np.sin(p[...,0]*60+3*np.sin(p[...,1]*14))
    attacca(F,'punta_b',punta,(-.22,-.74,.02),(.22,-.18,.42),.0085,O,cp,'pelo')
    L=[]
    for s in(-1,1):   # riccioli ai lati, sotto il berretto
        for i in range(9):a=s*(1.15+.13*(i%3)*1.4);c=O+V(.305*np.sin(a),.10-.070*(i//3),-.03+.315*np.cos(a));L.append(palla(tuple(c),.052,10))
    F.add('riccioli',unisci(*L),cp,'pelo','testa')
    def ber(p):   # berretto a punta tonda
        y=p[...,1];q=np.stack([p[...,0],y,p[...,2]],-1);d=ell(q,(0,.17,-.045),(.335,.37,.345));d=np.maximum(d,.155+.05*np.cos(np.arctan2(p[...,0],p[...,2]))*0+.045*np.clip(1-np.abs(p[...,0])/.2,0,1)*(p[...,2]>0)-y);return np.maximum(d,-ell(p,(0,.08,-.045),(.285,.245,.285)))
    attacca(F,'berretto',ber,(-.40,.08,-.44),(.40,.60,.36),.0095,O,bi,'lino')
    def fas(x0):   # le tre strisce rosse
        t=np.linspace(-.05,1,40)*np.pi*.44;return tubo(np.stack([x0*np.cos(t)*1.0+O[0],O[1]+.17+.375*np.sin(t),O[2]-.045+np.sqrt(np.maximum(.0,.352**2-(x0*1.05)**2))*np.cos(t)],-1),.017,8)
    F.add('fasce',unisci(fas(0),fas(-.20),fas(.20)),ro,'lino','testa');a=u=np.linspace(0,2*np.pi,90);F.add('bordo_b',tubo(np.stack([.335*np.sin(a),O[1]+.165+.045*np.clip(1-np.abs(np.sin(a))*1.65,0,1)*(np.cos(a)>0),O[2]-.045+.345*np.cos(a)],-1),.020,8),ro,'lino','testa')
    v,uv=veste(PR,15,seme=204,sz=.86,nv=130,nu=300,prof_p=.07);F.add('tunica',v,bi,'lino','corpo',uv)
    # mantello aperto davanti, fermato al collo
    prof=[(2.07,.17,0),(2.0,.33,0),(1.88,.455,.0),(1.62,.52,.0),(1.30,.56,-.01),(.95,.60,-.03),(.55,.64,-.05),(.24,.67,-.06)]
    v2,uv2=veste(prof,14,seme=205,sz=.88,nv=130,nu=300,prof_p=.09);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.24,1.2,1.8,2.0],[.50,.40,.22,.05]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap))&(c[:,1]<2.05);tm=tt[k];F.add('mantello',(vv,tm),ro,'velluto','corpo',uv2)
    F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#d9b98a','lino','corpo')
    F.add('collo_m',tubo(np.stack([.20*np.sin(u),2.055+.015*np.cos(u),.01+.195*np.cos(u)],-1),.040,10),ro,'velluto');F.add('fermaglio',palla((0,1.99,.235),.050,14,(1,1,.5)),'#d6a94a','oro','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.145,.135,.095),col=ro if 0 else bi,mat='lino',polso=(ro,'lino'),seme=s+207,manica=1.2,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#5a3a26');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,cassiodoro=cassiodoro).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
