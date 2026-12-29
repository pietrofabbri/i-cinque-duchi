"""Le figure del film prima della tappa 3-3: Augusto, lo stesso di figure303.py.
Volto dal busto Bevilacqua (Gliptoteca di Monaco, primo secolo d.C.), con la corona di quercia. I ritratti ufficiali lo mostrano sempre giovane. Colori immaginati.
python3 figure303.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, augusto nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;from figure220 import augusto;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,augusto=augusto).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
