"""La figura nuova del film prima della tappa 3-5: Pericle.
Volto, barba a riccioli ed elmo tirato indietro dal busto dell'Altes Museum di Berlino, copia romana. Colori immaginati.
python3 figure305.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, pericle nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
from figure301 import ricci
from figure11 import attacca
def pericle():
    F=Fig();O=V(0,2.47,.03);ca='#cf9870';cp='#5a4230';br='#b98a3e'
    testa_vera(F,tuple(O),'pericle','pericle-berlino.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.97,luce=.35)
    def elmo(p):   # elmo corinzio spinto indietro: calotta lunga, visiera sulla fronte
        y,z=p[...,1],p[...,2];c,s=np.cos(.42),np.sin(.42);q=np.stack([p[...,0],(y-.22)*c-(z+.06)*s,(y-.22)*s+(z+.06)*c],-1)
        d=ell(q,(0,.05,-.02),(.318,.330,.375));d=su(d,ell(q,(0,-.02,.24),(.215,.175,.200)),.09);d=np.maximum(d,(.150+.10*np.abs(p[...,0])-.32*np.clip(-z-.05,0,.4))-y);return np.maximum(d,-ell(p,(0,.05,-.04),(.272,.285,.300)))
    attacca(F,'elmo',elmo,(-.42,-.12,-.60),(.42,.80,.55),.011,O,br,'oro')
    u=np.linspace(0,1,60);F.add('cresta',tubo(np.stack([0*u,.36+.30*np.sin(np.pi*(.18+.72*u)),.36-.80*u],-1)+O,.018,8),'#8f6424','oro','testa')
    for s in(-1,1):F.add('foro_'+('s' if s<0 else 'd'),tuple(np.add(v,O) if i==0 else v for i,v in enumerate(palla((s*.115,.335,.335),.058,14,(1.15,.42,.55)))),'#3a2a18','cuoio','testa')
    g=np.random.default_rng(5);R=[]
    for i in range(54):
        a=g.uniform(1.0,1.75)*g.choice([-1,1]);y=g.uniform(-.14,.15);k=np.sqrt(max(.05,1-((y-.05)/.32)**2));R.append((.300*k*np.sin(a),y,-.045+.310*k*np.cos(a),g.uniform(.026,.038)))
    ricci(F,'ricci',R,O,cp);barba(F,O,cp,giu=.34,largo=.200);R=[]
    for i in range(80):
        a=g.uniform(-1.25,1.25);y=g.uniform(-.35,-.18);r=np.interp(y,[-.36,-.28,-.18],[.14,.200,.215]);R.append((r*np.sin(a),y,.075+r*.98*np.cos(a),g.uniform(.018,.028)))
    ricci(F,'ricci_b',R,O,'#6c523e')
    return antico(F,ca,'#f0e8d6','#3f6f8a',orlo='#c9a04a',seme=305,mani=(.5,.25))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,pericle=pericle).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
