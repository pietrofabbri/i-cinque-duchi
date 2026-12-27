"""La figura nuova del film prima della tappa 1-14: Beatrice II d'Este (circa 1226-1262), monaca benedettina.
Il volto viene dal quadro di Bartolomeo Veneto, dipinto circa 250 anni dopo di lei: non e' dal vero. L'abito nero da benedettina e' rifatto, perche' nel quadro e' vestita da dama del Cinquecento.
python3 figure14.py scrive figure.pkl e volti.png con borso, paggio, beatrice nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure12 import monaca
def beatrice():return monaca('beatrice','beatrice-bartolomeo.jpg','#37333c','#efc6a6',naso=.9)
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,beatrice=beatrice).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
