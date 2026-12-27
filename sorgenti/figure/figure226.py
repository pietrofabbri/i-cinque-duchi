"""Le figure del film prima della tappa 2-26: nessuna nuova. Lucrezia viene da figure13 (ritratto di Dosso, discusso), Isabella da figure201.
python3 figure226.py scrive figure.pkl e volti.png nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f,numpy as np,pickle
from figure import abbassa
from figure21 import ercole1
from figure13 import lucrezia
from figure201 import isabella
if __name__=='__main__':
    D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,lucrezia=lucrezia).items():
        F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
