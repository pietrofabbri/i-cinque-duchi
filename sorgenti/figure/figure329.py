"""La figura nuova del film prima della tappa 3-29: il tipografo di Roma. Personaggio inventato.
Volto preso da un cortigiano del palio di Schifanoia, con la barba corta; grembiule come Cossa del film 15, senza pennello, con le macchie d'inchiostro.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure15 import cossa
from figure18 import barba
def tipografo():
    F=cossa(('c3','schifanoia-aprile-palio.jpg'),'#d89f78','#2e221d','#8a4634','#35313c','#3d4a5c');barba(F,V(0,2.42,.03),'#2e221d',giu=.27,largo=.188)
    for k in('pennello','setole','colore0','colore1','colore2','colore3'):F.p.pop(k,None)
    g=np.random.default_rng(329);L=[]
    for _ in range(11):
        yy=g.uniform(.98,1.72);a=g.uniform(-.55,.55)*(.7 if yy>1.4 else 1.4);rr=np.interp(yy,[.86,1.08,1.26,1.36,1.44,1.66,1.90],[.515,.485,.435,.392,.402,.437,.425])+.002;L.append(palla((rr*np.sin(a),yy,rr*np.cos(a)*.90),g.uniform(.014,.034),10,(1,1.2,.35)))
    F.add('inchiostro',unisci(*L),'#23202a','lino');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,tipografo=tipografo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
