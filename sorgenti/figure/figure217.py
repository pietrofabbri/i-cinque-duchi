"""La figura nuova del film prima della tappa 2-17: Tiberio Gracco.
Volto dal bronzo di Eugene Guillaume (Ottocento, Museo d'Orsay): di Tiberio Gracco non resta un ritratto antico sicuro, quindi e' un volto immaginato da uno scultore. Colori immaginati.
python3 figure217.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, gracco nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def gracco():
    F=Fig();O=V(0,2.47,.03);ca='#d6a580';cp='#4a3426'
    testa_vera(F,tuple(O),'gracco','gracco-guillaume.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35)
    return antico(F,ca,'#f3ecdc','#f7f2e6',orlo='#f3ecdc',seme=217,mani=(.25,.5),toga=True)
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,gracco=gracco).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
