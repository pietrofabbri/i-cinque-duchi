"""B. R. Ambedkar (film 417). Volto da una fotografia vera (Commons, dominio pubblico): capelli pettinati indietro, occhiali tondi, giacca scura, cravatta a righe. I colori sono immaginati."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def ambedkar():
    F=Fig();O=V(0,2.45,.03);ca='#b98058';cp='#1d1816'
    testa_vera(F,tuple(O),'ambedkar4','ambedkar4.jpg',cp,'#22160f',carne=ca,taglio='niente',collo=.08,largo=.126,uniforme=.95,luce=.45,simm=.8);sopracciglia(F,O,cp,.010)
    calotta_capelli(F,O,cp,fronte=.235,lungo=-.02,lati=.222,mosso=.003);R=[]
    for x in np.linspace(-.235,.235,17):h=np.sqrt(1-(x/.33)**2);R.append(tubo([tuple(O+V(x*.92,.250+.038*h-.02*(abs(x)>.2),.20*h+.02)),tuple(O+V(x*1.03,.325*h+.035,.10*h)),tuple(O+V(x*1.08,.365*h+.02,-.06)),tuple(O+V(x*1.05,.29*h,-.25*h)),tuple(O+V(x*.9,.10,-.335*h))],np.array([.020,.036,.040,.036,.022]),9))
    F.add('pettinati',unisci(*R),cp,'pelo','testa');occhiali(F,O)
    completo(F,'#2c3340','#5a6a86',None,carne=ca,righe='#d8dde4',mani=(.35,.55),seme=471)
    return F
if __name__=='__main__':salva(ambedkar=ambedkar)
