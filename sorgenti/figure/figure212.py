"""La figura nuova del film prima della tappa 2-12: Annibale.
Volto dal busto di marmo trovato a Capua, che la tradizione dice di Annibale; molti studiosi lo mettono in dubbio. Elmo semplificato da quello del busto; corazza, mantello e colori immaginati.
python3 figure212.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, annibale nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure23 import barba
from figure202 import antico
def annibale():
    F=Fig();O=V(0,2.47,.03);ca='#c98f64';cp='#33241c';br='#c79a48'
    testa_vera(F,tuple(O),'annibale','annibale-capua.jpg',cp,'#3a281c',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.97,luce=.4);barba(F,O,cp,giu=.36,largo=.190)
    def elmo(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];g=ell(p,(0,.095,-.04),(.345,.340,.365));bordo=.115+.055*np.cos(a)-.16*sm(1.7,2.7,np.abs(a));d=np.maximum(g,bordo-y);d=np.maximum(d,-ell(p,(0,.075,-.04),(.318,.310,.338)));falda=np.maximum(np.abs(y-bordo-.012)-.018,np.abs(g-.004)-.020);d=su(d,falda,.012)
        cr=np.maximum(ell(p,(0,.16,-.06),(.030,.345,.40)),.30-np.sqrt(p[...,1]**2+p[...,2]**2)*1.0);return su(d,np.maximum(cr,.10-y),.01)
    attacca(F,'elmo',elmo,(-.42,-.12,-.52),(.42,.56,.42),.009,O,br,'oro')
    def cresta(p):
        a=np.arctan2(p[...,1]-.10,p[...,2]+.06);r=np.sqrt((p[...,1]-.10)**2+(p[...,2]+.06)**2);d=np.maximum(np.maximum(np.abs(p[...,0])-.040,np.abs(r-.44)-.075-.008*np.sin(a*60)),np.maximum(.55-a,a-3.0));return d
    attacca(F,'cresta',cresta,(-.08,-.02,-.66),(.08,.70,.50),.0085,O,'#a32f2f','pelo')
    return antico(F,ca,'#7a3b2e','#2f5f7a',orlo=br,seme=212,mani=(.5,.25))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,annibale=annibale).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
