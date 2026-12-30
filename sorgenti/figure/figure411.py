"""Al-Khwarizmi (film 411). Nessun ritratto dal vero. Volto in prestito dal ritratto dell'ambasciatore persiano Naqd Ali Beg, di Richard Greenbury, 1626 (Londra): quindi inventato. Turbante e veste generici dell'epoca abbaside."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def khwa():
    F=Fig();O=V(0,2.46,.03);ca='#c99468';cp='#2e2420'
    testa_vera(F,tuple(O),'khwa4','naqd-ali-beg.jpg',cp,'#2a1c14',carne=ca,taglio='niente',collo=.08,largo=.124,uniforme=.94,luce=.6);calotta_capelli(F,O,cp,fronte=.12,lungo=-.06);sopracciglia(F,O,cp,.012);baffi(F,O,cp,giu=-.17,largo=.11,sp=.018)
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.60,p[...,1],p[...,2]],-1),(0,-.215,.150),(0,-.42,.185),.105,.052),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.02,.05),(.150,-.24,.14),.040,.070),.04)+.007*np.sin(p[...,0]*120+p[...,1]*30)*np.sin(p[...,1]*90),-ell(p,(0,-.148,.300),(.075,.030,.10))),(-.30,-.54,-.04),(.30,.04,.34),.0075,O,cp,'pelo')
    turbante(F,O,'#f2ead6',r=(.375,.185,.365),y=.265,giri=44,piu='#2f6a72')
    v,t=tubo([(.17,.20,-.30),(.22,.02,-.32),(.23,-.22,-.28),(.21,-.44,-.22)],np.array([.06,.075,.08,.055]),12);F.add('coda_t',(v+O,t),'#f2ead6','lino','testa')
    corpo(F,'#d9c9a0',seme=411,carne=ca,cinta='#8a4a2c',mani=(.35,.55),sc='#7a4a2c',polso=('#c99a45','broccato'),manica=1.55);mantello(F,'#2f6a72',seme=412,apre=.62,orlo='#c99a45',basso=.16)
    return F
if __name__=='__main__':salva(khwarizmi=khwa)
