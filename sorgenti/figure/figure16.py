"""La figura nuova del film prima della tappa 1-16: Pellegrino Prisciani, bibliotecario degli Este (verso il 1435 - 1518).
Dalla medaglia di Sperandio (1473) vengono il berretto a tronco di cono con la tesa rialzata, i capelli corti, il viso rasato, il collo alto e la veste a pieghe. La medaglia e' di profilo: il viso di fronte e' di un cavaliere senza nome del Salone dei Mesi, un po' appesantito.
python3 figure16.py scrive figure.pkl e volti.png con borso, paggio, prisciani nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
def prisciani():
    F=Fig();ca='#ddab88';ve='#33456b'
    testa_vera(F,(0,2.45,.03),'prisciani','schifanoia-cavalieri.jpg','#3a2a22','#4a3a28',carne=ca,taglio='corto',collo=.075,largo=.128,uniforme=.95,luce=.9,naso=.9,pulisci=2.)
    fo=lambda q:.006*np.sin(5*q)
    b=tornio([(.02,.300),(.05,.318),(.20,.330),(.36,.350),(.385,.345),(.40,.31),(.395,.15),(.390,.001)],84,1,1.05,fo);F.add('berretto',(b[0]+V(0,2.60,-.02),b[1]),'#7d1f2a','velluto','testa')
    b=tornio([(-.03,.318),(-.02,.345),(.06,.372),(.115,.378),(.125,.362),(.08,.340),(.0,.325)],84,1,1.05,lambda q:.02*np.cos(q));F.add('tesa',(b[0]+V(0,2.60,-.02),b[1]),'#8f2a35','velluto','testa')
    u=np.linspace(0,2*np.pi,100);F.add('collo',unisci(*[tubo(np.stack([(.165+.012*k)*np.sin(u),np.full(100,2.135-.045*k),.02+(.16+.012*k)*np.cos(u)],-1),.030,10) for k in range(2)]),ve,'velluto','corpo');F.add('camicia',tubo(np.stack([.158*np.sin(u),2.175+0*u,.02+.152*np.cos(u)],-1),.018,8),'#f3ede0','lino')
    v,uv=veste([(2.08,.17,0),(1.99,.33,0),(1.86,.45,.02),(1.62,.47,.06),(1.36,.455,.09),(1.08,.50,.12),(.60,.57,.15),(.07,.64,.18)],18,seme=161,nv=140,nu=300,sz=.87);F.add('veste',v,ve,'velluto','corpo',uv)
    F.add('cintura',tubo(np.stack([.468*np.sin(u),1.37-.03*np.cos(u),.468*.89*np.cos(u)],-1),.030,8),'#5a2f1a','cuoio')
    # chiavi dell'archivio appese alla cintura
    L=[]
    for k,(x,l) in enumerate(((.17,.20),(.22,.16),(.27,.22))):
        z=.41-.02*k;L+=[tubo(np.array([(x,1.32,z),(x+.004,1.32-l*.5,z+.03),(x+.006,1.32-l,z+.04)]),.009,6),tubo(np.stack([x+.030*np.sin(u[::6]),1.32-.03+.030*np.cos(u[::6]),0*u[::6]+z+.012],-1),.007,6),palla((x+.02,1.33-l,z+.04),.018,8,(1.3,.8,.5))]
    F.add('chiavi',unisci(*L),'#d9a94e','oro')
    for s in(-1,1):braccio(F,s,(s*.35,1.92,0),(s*.54,1.50,.08),(s*.36,1.28,.38),r=(.160,.150,.092),col=ve,mat='velluto',polso=('#8f2a35','velluto'),seme=s+161,manica=1.35,presa=.2,ms=1.03,carne=ca)
    scarpe(F,'#2a1d18');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,prisciani=prisciani).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
