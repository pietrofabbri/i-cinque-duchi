"""Le figure del film prima della tappa 3-12: Alcuino. Volto inventato (un cortigiano di Schifanoia, invecchiato), tonsura e tonaca come Guido del film 4. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
def alcuino():
    from figure4 import guido
    return guido(('c3','schifanoia-aprile-palio.jpg'),'#c9c1b2','#d8cbb0','#dfb08e','#5a4a40',dict(occhi_=1.05,uniforme=.7,luce=.6))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,alcuino=alcuino).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
