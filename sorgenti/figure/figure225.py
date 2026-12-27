"""Le figure del film prima della tappa 2-25: nessuna nuova. Rossetti viene da figure21 (volto inventato), Isabella da figure201.
python3 figure225.py scrive figure.pkl e volti.png nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f,numpy as np,pickle
from figure import abbassa
from figure21 import ercole1,rossetti
from figure201 import isabella
if __name__=='__main__':
    D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,rossetti=rossetti).items():
        F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
