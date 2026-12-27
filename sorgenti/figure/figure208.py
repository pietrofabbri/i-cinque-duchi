"""La figura nuova del film prima della tappa 2-8: Leonardo da Vinci.
Volto, capelli lunghi e barba dal disegno di Torino (verso il 1515), che la tradizione chiama autoritratto; molti studiosi lo mettono in dubbio. A Milano era piu' giovane: qui la barba e' castana e grigia. Veste rosa: un biografo del Cinquecento racconta che la portava.
python3 figure208.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, leonardo nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure23 import barba
from figure202 import PR
def leonardo():
    F=Fig();O=V(0,2.47,.03);ca='#dcab88';cp='#8a7258';ro='#c9707c';ve='#3f5247';u=np.linspace(0,2*np.pi,90)
    testa_vera(F,tuple(O),'leonardo','leonardo-torino.jpg',cp,'#4f5a4a',carne=ca,taglio='niente',collo=.06,largo=.118,uniforme=.95,luce=.4);barba(F,O,cp,giu=.60,largo=.182)
    def punta(p):
        t=np.clip((-.24-p[...,1])/.40,0,1);d=np.sqrt(p[...,0]**2+((p[...,2]-(.20+.05*t))/.62)**2)-(.160*(1-t)**.6+.010);d=np.maximum(d,p[...,1]+.22);d=np.maximum(d,-.64-p[...,1]);return d+.010*np.sin(p[...,0]*52+3*np.sin(p[...,1]*13))
    attacca(F,'punta_b',punta,(-.24,-.68,.0),(.24,-.18,.42),.0085,O,cp,'pelo')
    def chi(p):   # capelli lunghi e ondulati, fronte alta e scoperta
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];R=.315+.06*sm(.04,-.25,y);d=ell(p,(0,.070,-.050),(.322,.315,.335));c=np.sqrt(p[...,0]**2+((p[...,2]+.055)/.98)**2)-R;d=np.where(y<.05,c,d)
        d=d-.014*np.sin(y*36+a*4)*sm(.18,-.02,y)-.009*np.sin(a*26+3*np.sin(y*8));d=np.maximum(d,-.52-y-.02*np.sin(a*7));d=np.maximum(d,-(np.where(y<.02,np.sqrt(p[...,0]**2+(p[...,2]+.05)**2)-.250,ell(p,(0,.045,-.045),(.245,.250,.250)))))
        vi=np.maximum(np.abs(p[...,0])-.226,-(p[...,2]-.02));vi=np.maximum(vi,y-(.275-.10*(p[...,0]/.2)**2));return ss(d,vi,.02)
    attacca(F,'capelli',chi,(-.46,-.58,-.48),(.46,.44,.40),.0095,O,cp,'pelo')
    v,uv=veste(PR,15,seme=208,sz=.86,nv=130,nu=300,prof_p=.07);F.add('tunica',v,ro,'lino','corpo',uv)
    prof=[(2.07,.17,0),(2.0,.33,0),(1.88,.445,.0),(1.62,.50,.0),(1.30,.54,-.01),(.95,.58,-.03),(.72,.60,-.04)]
    v2,uv2=veste(prof,14,seme=209,sz=.88,nv=130,nu=300,prof_p=.08);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.72,1.2,1.8,2.0],[.36,.30,.18,.05]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap))&(c[:,1]<2.05);tm=tt[k];F.add('mantello',(vv,tm),ve,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#8f7a5a','lino','corpo')
    F.add('collo_m',tubo(np.stack([.20*np.sin(u),2.055+.015*np.cos(u),.01+.195*np.cos(u)],-1),.032,10),ve,'velluto')
    F.add('cinta',tubo(np.stack([.402*np.sin(u),1.36+0*u,.05+.402*.86*np.cos(u)],-1),.022,8),'#4a3020','cuoio','corpo')
    for s,p in zip((-1,1),(.25,.6)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.145,.130,.085),col=ro,mat='lino',polso=(ve,'velluto'),seme=s+211,manica=1.1,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#4a3020');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,leonardo=leonardo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
