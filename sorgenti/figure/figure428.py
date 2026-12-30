"""George Orwell (film 428). Volto da una fotografia vera, quella della tessera del sindacato dei giornalisti (Commons, dominio pubblico): capelli scuri folti e alti, baffi sottili, giacca di tweed. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def orwell():
    F=Fig();O=V(0,2.47,.03);ca='#e0b290';cp='#2e221c'
    testa_vera(F,tuple(O),'orwell4','orwell4.jpg',cp,'#5a7484',carne=ca,taglio='niente',collo=.095,largo=.112,uniforme=.94,luce=.4);sopracciglia(F,O,cp,.010);calotta_capelli(F,O,cp,fronte=.235,lungo=.0,lati=.222,mosso=.003);R=[]
    for x in np.linspace(-.245,.245,17):h=np.sqrt(1-(x/.34)**2);R.append(tubo([tuple(O+V(x*.92,.245+.045*h,.21*h+.02)),tuple(O+V(x*1.10,.375*h+.05,.13*h)),tuple(O+V(x*1.16,.415*h+.03,-.06)),tuple(O+V(x*1.10,.30*h,-.27*h)),tuple(O+V(x*.9,.08,-.335*h))],np.array([.024,.046,.050,.042,.022]),9))
    F.add('ciuffo',unisci(*R),cp,'pelo','testa');baffi(F,O,cp,giu=-.112,largo=.10,sp=.010)
    completo(F,'#7a6248','#4a5a44',None,carne=ca,gilet='#6a6a4a',panta='#5a5560',mani=(.45,.45),seme=501)
    return F
if __name__=='__main__':salva(orwell=orwell)
