"""La figura nuova del film prima della tappa 3-1: Eratostene. Con Alfonso (figure8) e Lucrezia (figure13), che tornano per tutto il terzo anno.
Fronte calva, ricci ai lati e barba dall'incisione settecentesca «Eratosthenes, ex Dactylioth. Lippert.», presa da una gemma: l'identita' non e' sicura. E' di profilo, quindi il viso di fronte e' in prestito dal busto di Cicerone. Colori immaginati.
python3 figure301.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, eratostene nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure23 import barba
from figure202 import antico
def ricci(F,nome,dove,O,col,mezzo=.0):
    L=[palla((x,y,z),r,10,(1,.85,1)) for x,y,z,r in dove];F.add(nome,tuple(np.add(v,O) if i==0 else v for i,v in enumerate(unisci(*L))),col,'pelo','testa')
def eratostene():
    F=Fig();O=V(0,2.47,.03);ca='#c68d66';cp='#b9b0a4'
    testa_vera(F,tuple(O),'cicerone','cicerone-thorvaldsen.jpg',cp,'#4a3a26',carne=ca,taglio='niente',collo=.07,largo=.124,uniforme=.97,luce=.35)
    def lati(p):   # corona di capelli: fronte e cima libere
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.050,-.050),(.292,.300,.305));d=np.maximum(d,(1.28-np.abs(a))*.24);d=np.maximum(d,y-(.10+.05*np.cos(a)));d=np.maximum(d,-.21-y);d=np.maximum(d,-ell(p,(0,.05,-.045),(.225,.24,.24)));return d+.006*np.sin(y*46+5*np.sin(a*5))
    attacca(F,'capelli',lati,(-.40,-.28,-.42),(.40,.30,.30),.0095,O,cp,'pelo')
    g=np.random.default_rng(3);R=[]
    for i in range(74):
        a=g.uniform(1.42,2*np.pi-1.42);y=g.uniform(-.19,.10);k=np.sqrt(max(.05,1-((y-.05)/.30)**2));R.append((.292*k*np.sin(a),y,-.05+.305*k*np.cos(a),g.uniform(.030,.046)))
    ricci(F,'ricci',R,O,cp);barba(F,O,cp,giu=.42,largo=.200)
    R=[]
    for i in range(46):
        a=g.uniform(-1.15,1.15);y=g.uniform(-.40,-.20);r=np.interp(y,[-.42,-.30,-.20],[.13,.20,.215]);R.append((r*np.sin(a),y,.075+r*.98*np.cos(a),g.uniform(.022,.034)))
    ricci(F,'ricci_b',R,O,'#a89e90')
    return antico(F,ca,'#efe4cc','#2f7a86',orlo='#e0a63a',seme=301,mani=(.5,.25))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,eratostene=eratostene).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
