"""La figura nuova del film prima della tappa 3-15: Dosso Dossi.
Volto inventato: non c'e' un ritratto sicuro. Lineamenti di un cortigiano del palio di Schifanoia, con la barba; grembiule e pennello come Cossa del film 15.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure15 import cossa
from figure23 import barba
def dosso():
    F=cossa(('c4','schifanoia-aprile-palio.jpg'),'#dba67e','#3b2820','#2f6a68','#2a2836','#5a3a5e');barba(F,V(0,2.42,.03),'#3b2820',giu=.33,largo=.195)
    return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,dosso=dosso).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
