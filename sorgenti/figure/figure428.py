"""George Orwell (film 428). Volto da una fotografia vera, quella della tessera del sindacato dei giornalisti (Commons, dominio pubblico): capelli scuri folti e alti, baffi sottili, giacca di tweed. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def orwell():
    F=Fig();O=V(0,2.47,.03);ca='#e0b290';cp='#40302a'
    testa_vera(F,tuple(O),'orwell4','orwell4.jpg',cp,'#5a7484',carne=ca,taglio='niente',collo=.095,largo=.112,uniforme=.94,luce=.4);sopracciglia(F,O,cp,.010);
    def onde(p):
        x=np.abs(p[...,0]);d=ell(p,(0,.065,-.050),(.306,.330,.322))
        d=np.minimum(d,ell(np.stack([x,p[...,1],p[...,2]],-1),(.135,.285,.070),(.165,.115,.165)));d=np.minimum(d,ell(np.stack([x,p[...,1],p[...,2]],-1),(.265,.170,.0),(.075,.150,.150)))
        viso=np.maximum(np.maximum(x-(.222-.10*np.clip((p[...,1]-.15)/.1,0,1)),-(p[...,2]-.02)),p[...,1]-.222);d=ss(d,viso,.018);d=np.maximum(d,-.03-p[...,1]);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+.0055*np.sin(p[...,0]*95+7*p[...,2])
    attacca(F,'capelli',onde,(-.46,-.10,-.46),(.46,.50,.36),.0088,O,cp,'pelo');baffi(F,O,cp,giu=-.112,largo=.10,sp=.010)
    completo(F,'#7a6248','#4a5a44',None,carne=ca,gilet='#6a6a4a',panta='#5a5560',mani=(.45,.45),seme=501)
    return F
if __name__=='__main__':salva(orwell=orwell)
