"""La figura nuova del film prima della tappa 2-11: Zenone di Elea.
Volto da un'incisione antica (Rijksmuseum) di un'erma con la scritta ZENON: puo' essere Zenone di Elea o un altro Zenone. Veste gialla e verde come nell'affresco dell'Escorial con le porte della verita' e della falsita'.
python3 figure211.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, zenone nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def zenone():
    F=Fig();O=V(0,2.47,.03);ca='#d2a07a';cp='#8a7f72'
    testa_vera(F,tuple(O),'zenone','zenone-incisione.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35);barba(F,O,cp,giu=.44,largo=.195)
    return antico(F,ca,'#5f9a7c','#e0a03c',orlo='#f3ead8',seme=211,mani=(.5,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,zenone=zenone).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
