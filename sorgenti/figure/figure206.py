"""La figura nuova del film prima della tappa 2-6: Parmenide.
Volto dalla testa di marmo trovata a Velia e montata sull'erma con il suo nome; secondo altri studiosi raffigura il filosofo Metrodoro (Treccani, Enciclopedia dell'arte antica). Colori immaginati.
python3 figure206.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, parmenide nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def parmenide():
    F=Fig();O=V(0,2.47,.03);ca='#d2a07a';cp='#6a5a48'
    testa_vera(F,tuple(O),'parmenide','parmenide-velia.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35);barba(F,O,cp,giu=.44,largo=.195)
    return antico(F,ca,'#e0a63a','#8f3a4a',orlo='#e8c46a',seme=206,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,parmenide=parmenide).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
