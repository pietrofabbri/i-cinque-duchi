"""La figura nuova del film prima della tappa 3-9: Alessandro Magno.
Volto e capelli a criniera da una testa della Ny Carlsberg Glyptotek di Copenaghen, copia romana. Colori immaginati.
python3 figure309.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, alessandro nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
from figure301 import ricci
def alessandro():
    F=Fig();O=V(0,2.47,.03);ca='#dfae86';cp='#b07d42'
    testa_vera(F,tuple(O),'alessandro','alessandro-glyptotek.jpg',cp,'#5a4a30',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.97,luce=.35)
    g=np.random.default_rng(9);L=[]
    for i in range(190):   # criniera di ciocche mosse, che si alza sulla fronte
        a=g.uniform(-np.pi,np.pi);h=g.uniform(-.24,.33)
        if abs(a)<1.12 and h<.215-.10*max(0,abs(a)-.7):continue
        k=np.sqrt(max(.05,1-((h-.06)/.36)**2));r=.312*k+.02*(h<0);c=np.array([r*np.sin(a),h+(.02 if abs(a)<.9 else 0),-.045+(r+.012)*np.cos(a)]);L.append(palla(tuple(c),g.uniform(.040,.062),9,(.75,1.15,.75)))
    F.add('criniera',tuple(np.add(v,O) if i==0 else v for i,v in enumerate(unisci(*L))),cp,'pelo','testa')
    F.add('nastro',tubo(np.stack([.318*np.sin(np.linspace(1.0,2*np.pi-1.0,70)),.20+.0*np.linspace(0,1,70),-.045+.330*np.cos(np.linspace(1.0,2*np.pi-1.0,70))],-1)+O,.020,9),'#f0e8d8','lino','testa')
    return antico(F,ca,'#f1e8d4','#6a3a72',orlo='#d9a441',seme=309,mani=(.5,.25))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,alessandro=alessandro).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
