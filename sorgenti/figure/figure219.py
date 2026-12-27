"""La figura nuova del film prima della tappa 2-19: Porsenna.
Di Porsenna non resta nessun ritratto. Volto e capelli dallo sposo del Sarcofago degli Sposi (Louvre, 520-510 a.C.), una terracotta etrusca dei suoi anni: e' un altro etrusco. Vesti immaginate.
python3 figure219.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, porsenna nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def porsenna():
    F=Fig();O=V(0,2.47,.03);ca='#c98a5e';cp='#a87a45'
    testa_vera(F,tuple(O),'porsenna','porsenna-sposi.jpg',cp,'#4a3a26',carne=ca,taglio='onde',collo=.07,largo=.124,uniforme=.9,luce=.3);barba(F,O,'#4a3424',giu=.34,largo=.175)
    return antico(F,ca,'#c9503a','#2f6f73',orlo='#e8c46a',seme=219,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,porsenna=porsenna).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
