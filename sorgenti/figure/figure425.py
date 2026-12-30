"""Frederick Douglass (film 425). Volto da una fotografia vera del 1879 (Commons, dominio pubblico): capelli bianchi e folti pettinati indietro, barba grigia, giacca scura, papillon nero. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def douglass():
    F=Fig();O=V(0,2.46,.03);ca='#a5714e';cp='#d9d4ca'
    testa_vera(F,tuple(O),'douglass4','douglass-1879.jpg',cp,'#22160f',carne=ca,taglio='niente',collo=.085,largo=.130,uniforme=.95,luce=.4);sopracciglia(F,O,'#8a8680',.012)
    def chioma(p):
        a=np.arctan2(p[...,0],p[...,2]);d=ell(p,(0,.085,-.075),(.355,.335,.345));d=su(d,cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.27,.05,-.09),(.27,-.15,-.12),.105,.085),.06);ap=np.maximum(np.maximum(np.abs(p[...,0])-(.225-.10*np.clip(p[...,1]/.3,0,1)),-(p[...,2]-.03)),p[...,1]-.245);d=ss(d,ap,.025);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+.010*np.sin(a*26+4*np.sin(p[...,1]*11))
    attacca(F,'capelli',chioma,(-.46,-.30,-.48),(.46,.48,.36),.0092,O,cp,'pelo')
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.40,.175),.105,.070),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.03,.06),(.150,-.25,.14),.046,.076),.04)+.008*np.sin(p[...,0]*95)*np.sin(p[...,1]*82+1.2),-ell(p,(0,-.150,.300),(.080,.030,.10))),(-.32,-.60,-.06),(.32,.05,.38),.0080,O,'#a8a39a','pelo');baffi(F,O,'#b8b3aa',giu=-.18,largo=.12,sp=.024)
    completo(F,'#2a2a32','#23232a',None,carne=ca,gilet='#3a3a44',mani=(.35,.55),seme=491);F.add('papillon',unisci(palla((-.085,2.045,.27),.062,14,(1.25,.75,.45)),palla((.085,2.045,.27),.062,14,(1.25,.75,.45)),palla((0,2.045,.285),.032,12)),'#1c1a20','velluto','corpo')
    return F
if __name__=='__main__':salva(douglass=douglass)
