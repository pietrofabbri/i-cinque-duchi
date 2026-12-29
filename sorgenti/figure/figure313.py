"""Le figure del film prima della tappa 3-13: Alfonso, Lucrezia e Leonardo (film 208), gia' disegnati. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
if __name__=='__main__':
    import pickle,time;from figure208 import leonardo;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,leonardo=leonardo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
