"""La figura nuova del film prima della tappa 2-18: Giulio Cesare.
Volto dal busto trovato a Tuscolo (Museo di antichita' di Torino), forse l'unico ritratto fatto quando era vivo. Corona d'alloro e toga con la porpora, colori immaginati.
python3 figure218.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, cesare nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def cesare():
    F=Fig();O=V(0,2.47,.03);ca='#d6a580';cp='#8d8378'
    testa_vera(F,tuple(O),'cesare','cesare-tuscolo.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35)
    for s in(-1,1):   # la corona d'alloro
        L=[]
        for r in range(2):
            for k in range(9):
                x=s*(.10+.27*k+.12*r);R=.328+.012*r;c=O+V(R*np.sin(x),.205+.035*r-.055*(1-np.cos(x))/2+.018*(-1)**k,-.055+R*1.05*np.cos(x));q,t=palla((0,0,0),.056,9,(1.0,.42,.24));g=x+s*.35;z=.45*(-1)**k*s;q=np.stack([q[:,0]*np.cos(z)-q[:,1]*np.sin(z),q[:,0]*np.sin(z)+q[:,1]*np.cos(z),q[:,2]],-1);q=np.stack([q[:,0]*np.cos(g)+q[:,2]*np.sin(g),q[:,1],-q[:,0]*np.sin(g)+q[:,2]*np.cos(g)],-1);L.append((q+c,t))
        F.add('alloro_'+('s' if s<0 else 'd'),unisci(*L),'#4a7a3a','cuoio','testa')
    return antico(F,ca,'#f3ecdc','#7d2f55',orlo='#7a2a5a',seme=218,mani=(.25,.5),toga=True)
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,cesare=cesare).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
