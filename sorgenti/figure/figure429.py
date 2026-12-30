"""Marie Curie (film 429). Volto da una fotografia vera (circa 1920, Commons, dominio pubblico): capelli grigi raccolti e un po' scomposti, abito scuro, colletto a quadri. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def curie():
    F=Fig();O=V(0,2.43,.03);ca='#e6c0a4';cp='#b9b2a8'
    testa_vera(F,tuple(O),'curie4','curie4.jpg',cp,'#7a8a92',carne=ca,taglio='niente',collo=.055,largo=.108,uniforme=.94,luce=.35,occhi_=1.10);sopracciglia(F,O,'#8a8078',.008)
    def raccolti(p):
        a=np.arctan2(p[...,0],p[...,2]);d=ell(p,(0,.075,-.050),(.325,.335,.330));ap=np.maximum(np.maximum(np.abs(p[...,0])-(.230-.18*np.clip(p[...,1]/.3,0,1)),-(p[...,2]-.03)),p[...,1]-.250);d=ss(d,ap,.022);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));d=np.maximum(d,-.12-p[...,1]);return d+.008*np.sin(a*24+5*np.sin(p[...,1]*13))
    attacca(F,'capelli',raccolti,(-.44,-.20,-.46),(.44,.48,.36),.0092,O,cp,'pelo');F.add('crocchia',palla(tuple(O+V(0,.20,-.36)),.150,24,(1.1,.95,.8)),cp,'pelo','testa');F.add('ciocche',unisci(*[tubo([tuple(O+V(s*.24,.22+.04*k,.10-.05*k)),tuple(O+V(s*(.33+.02*k),.16+.05*k,.08-.07*k)),tuple(O+V(s*(.35+.03*k),.05+.06*k,.05-.07*k))],np.array([.016,.012,.004]),6) for s in(-1,1) for k in range(3)]),cp,'pelo','testa')
    corpo(F,'#2c2c38',mat='velluto',P=DONNA,seme=429,pieghe=14,carne=ca,mani=(.4,.4),polso=('#d8d4cc','lino'));F.add('colletto',tubo(np.stack([.175*np.sin(u),2.075+.022*np.cos(u),.025+.17*np.cos(u)],-1),.045,10),'#d8d4cc','lino','corpo');F.add('petto',unisci(tubo([(0,2.03,.24),(0,1.90,.345),(0,1.72,.385)],np.array([.055,.075,.030]),14)),'#c9c4bc','lino','corpo');F.add('quadri',unisci(*[palla((x,y,.300+.095*np.clip((2.03-y)/.2,0,1)+.052),.014,8) for y in(2.0,1.95,1.90,1.85,1.80) for x in(-.030,.030)]),'#4a4a58','lino','corpo')
    return F
if __name__=='__main__':salva(curie=curie)
