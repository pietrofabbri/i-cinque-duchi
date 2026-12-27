"""Il film prima della tappa 1-30: tornano le figure degli altri film. Nessun volto nuovo.
python3 figure30.py scrive figure.pkl e volti.png con borso, paggio e gli amici nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import salinguerra,guido
from figure7 import obizzo
from figure15 import cossa
from figure17 import marfisa
from figure21 import ercole1
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,salinguerra=salinguerra,guido=guido,obizzo=obizzo,cossa=cossa,marfisa=marfisa,ercole1=ercole1).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
