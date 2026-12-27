"""La figura nuova del film prima della tappa 2-9: Cicerone.
Volto dal busto di Bertel Thorvaldsen (1799-1800), copia di un originale romano dei Musei Capitolini. A Ferrara, a Palazzo Schifanoia, c'e' una copia fatta da Bartolomeo Cavaceppi. Toga bianca con la striscia rossa, colori immaginati.
python3 figure209.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, cicerone nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def cicerone():
    F=Fig();O=V(0,2.47,.03);ca='#e6bd98';cp='#9a9184'
    testa_vera(F,tuple(O),'cicerone','cicerone-thorvaldsen.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35)
    return antico(F,ca,'#f3ecdc','#f7f2e6',orlo='#a3304a',seme=209,mani=(.5,.25),toga=True)
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,cicerone=cicerone).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
