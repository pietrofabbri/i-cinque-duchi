"""Isabella di Castiglia (film 421). Volto dal ritratto del Prado (circa 1490, anonimo): capelli castani lisci con la riga in mezzo, velo leggero, abito di broccato scuro, camicia bianca, gioiello al collo."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def castiglia():
    F=Fig();O=V(0,2.43,.03);ca='#edc6a8';cp='#8a5534'
    testa_vera(F,tuple(O),'castiglia4','castiglia4.jpg',cp,'#5f7480',carne=ca,taglio='niente',collo=.055,largo=.110,uniforme=.93,luce=.4,occhi_=1.14);sopracciglia(F,O,'#9a6a48',.007)
    def lisci(p):
        a=np.arctan2(p[...,0],p[...,2]);d=ell(p,(0,.050,-.045),(.312,.322,.322));d=su(d,cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.262,.0,-.03),(.262,-.27,-.03),.070,.066),.04);d=su(d,cap(p,(0,.0,-.17),(0,-.28,-.17),.17,.15),.05);ap=np.maximum(np.maximum(np.abs(p[...,0])-np.clip(.215-.62*np.maximum(p[...,1]-.10,0),.0,.3),-(p[...,2]-.02)),p[...,1]-.275);d=ss(d,ap,.018);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+.0040*np.sin(a*60)
    attacca(F,'capelli',lisci,(-.42,-.38,-.44),(.42,.44,.36),.0092,O,cp,'pelo')
    attacca(F,'velo',lambda p:np.maximum(np.maximum(np.abs(ell(p,(0,.050,-.055),(.332,.345,.340)))-.010,p[...,2]-.03-.10*np.maximum(p[...,1]-.2,0)),-.33-p[...,1]),(-.44,-.36,-.46),(.44,.46,.16),.0088,O,'#f6efe0','lino')
    corpo(F,'#7a3426',mat='velluto',P=DONNA,seme=421,pieghe=15,carne=ca,mani=(.35,.35),polso=('#f6f0e2','lino'),man='#7a3426',mm='velluto',ms=1.02);v,uv=veste([(2.085,.165,.0),(2.00,.255,.005),(1.90,.318,.015),(1.80,.350,.025)],0,seme=2,sz=.90,nv=30,nu=200);F.add('camicia',v,'#f8f1e2','lino','corpo',uv);w=np.linspace(0,2*np.pi,90);F.add('bordo',tubo(np.stack([.362*np.sin(w),1.815+0*w,.030+.318*np.cos(w)],-1),.020,8),'#2a1c1a','velluto','corpo')
    collana(F,'#c98a3a',y=1.97,n=15,r=.018,z=.255,w=.17);F.add('gioiello',unisci(palla((0,1.87,.325),.040,14,(1,1.2,.6)),palla((0,1.81,.345),.020,10)),'#c9322e','gemma','corpo')
    return F
if __name__=='__main__':salva(castiglia=castiglia)
