"""La figura nuova del film prima della tappa 2-3: Romolo.
Romolo e' un personaggio di leggenda: nessun volto vero. Volto preso da un ritratto dipinto del II secolo dopo Cristo trovato in Egitto (uomo con la cinghia della spada);
barba e corona di foglie come sulla moneta di Gaio Memmio, dove i Romani lo immaginavano come il dio Quirino. Capelli corti: con quelli lunghi della moneta sembrava un altro personaggio. Colori immaginati.
python3 figure203.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, romolo nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure23 import barba
from figure202 import antico
def romolo():
    F=Fig();O=V(0,2.47,.03);ca='#d09c72';cp='#4a3324';ve='#5f8a45'
    testa_vera(F,tuple(O),'romolo','romolo-fayum-spada.jpg',cp,'#4a3420',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.85,luce=.5);barba(F,O,cp,giu=.33,largo=.180)
    L=[]
    for i in range(34):   # corona di foglie, aperta sul davanti
        a=.24+i*(2*np.pi-.48)/33;c=O+V(.345*np.sin(a),.215+.020*(-1)**i,-.030+.350*np.cos(a));L.append(palla(tuple(c),.040,8,(.75,.95,.75)))
    F.add('corona',unisci(*L),ve,'lino','testa')
    return antico(F,ca,'#b5562a','#4a5a78',orlo='#e8c46a',seme=203,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,romolo=romolo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
