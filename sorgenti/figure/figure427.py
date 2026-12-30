"""Florence Nightingale (film 427). Volto da una fotografia vera (circa 1860, Commons, dominio pubblico): riga in mezzo, cuffia di pizzo, colletto bianco, abito scuro. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def nightingale():
    F=Fig();O=V(0,2.43,.03);ca='#ebc4a6';cp='#4a3022'
    testa_vera(F,tuple(O),'nightingale4','nightingale4.jpg',cp,'#6a6a62',carne=ca,taglio='niente',collo=.055,largo=.108,uniforme=.95,luce=.35,occhi_=1.14);sopracciglia(F,O,cp,.008)
    def bande(p):
        a=np.arctan2(p[...,0],p[...,2]);d=ell(p,(0,.050,-.045),(.306,.318,.318));ap=np.maximum(np.maximum(np.abs(p[...,0])-np.clip(.225-.70*np.maximum(p[...,1]-.08,0),.0,.3),-(p[...,2]-.02)),p[...,1]-.285);d=ss(d,ap,.018);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));d=np.maximum(d,-.15-p[...,1]);return d+.0035*np.sin(a*60)
    attacca(F,'capelli',bande,(-.42,-.22,-.44),(.42,.44,.36),.0092,O,cp,'pelo')
    attacca(F,'cuffia',lambda p:np.maximum(np.maximum(np.abs(ell(p,(0,.050,-.055),(.335,.350,.345)))-.011,p[...,2]-.05-.10*np.maximum(p[...,1]-.2,0)),-.24-p[...,1])+.004*np.sin(p[...,1]*70)*np.sin(p[...,2]*60),(-.44,-.30,-.46),(.44,.46,.18),.0088,O,'#f8f3e8','lino')
    a=np.linspace(-2.15,2.15,70);F.add('pizzo',tubo(np.stack([(.345+.018*np.sin(a*22))*np.sin(a),.050+(.352+.018*np.sin(a*22))*np.cos(a),.07-.03*np.abs(np.sin(a))+.02*np.cos(a)],-1)+O,.028,8),'#fdfaf2','lino','testa');F.add('nastro',unisci(*[tubo([tuple(O+V(s*.29,-.20,.04)),tuple(O+V(s*.17,-.34,.13)),tuple(O+V(0,-.37,.20))],.020,7) for s in(-1,1)]),'#1f1c24','velluto','testa')
    corpo(F,'#3f3a4c',mat='velluto',P=DONNA,seme=427,pieghe=18,carne=ca,mani=(.35,.55),polso=('#f8f3e8','lino'),ms=1.0);v,uv=veste([(2.095,.165,.0),(2.03,.24,.005),(1.96,.31,.015),(1.925,.345,.02)],9,seme=2,sz=.90,nv=30,nu=240);F.add('colletto',v,'#fbf7ec','lino','corpo',uv);y=np.linspace(1.86,1.36,8);r=raggio(DONNA,y);F.add('bottoni',unisci(*[palla((0,q,b*.87+.035),.020,10) for q,b in zip(y,r)]),'#c9a24a','oro','corpo');F.add('grembiule',veste([(1.36,.335,.05),(1.05,.47,.10),(.60,.62,.15),(.22,.70,.18)],14,seme=6,sz=.90,nv=90,nu=260)[0],'#fbf7ec','lino','corpo') if 0 else None
    return F
if __name__=='__main__':salva(nightingale=nightingale)
