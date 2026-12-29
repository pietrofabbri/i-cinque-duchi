"""La figura nuova del film prima della tappa 3-4: Solone.
Volto da un busto di marmo del Museo archeologico di Napoli, chiamato Solone: copia romana, e che sia davvero lui non è sicuro. Colori immaginati.
python3 figure304.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, solone nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
from figure301 import ricci
def solone():
    F=Fig();O=V(0,2.47,.03);ca='#c98f68';cp='#6a5444'
    testa_vera(F,tuple(O),'solone','solone-napoli.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.126,uniforme=.97,luce=.35)
    g=np.random.default_rng(8);R=[]
    for i in range(120):
        a=g.uniform(-np.pi,np.pi);y=g.uniform(-.13,.33);
        if abs(a)<1.15 and y<.20+.03*np.cos(a*3):continue
        k=np.sqrt(max(.02,1-((y-.06)/.32)**2));R.append((.302*k*np.sin(a),y,-.045+.316*k*np.cos(a),g.uniform(.030,.046)))
    ricci(F,'ricci',R,O,cp);barba(F,O,cp,giu=.44,largo=.205);R=[]
    for i in range(60):
        a=g.uniform(-1.2,1.2);y=g.uniform(-.43,-.19);r=np.interp(y,[-.45,-.30,-.20],[.12,.205,.22]);R.append((r*np.sin(a),y,.075+r*.98*np.cos(a),g.uniform(.022,.036)))
    ricci(F,'ricci_b',R,O,'#7c6656')
    return antico(F,ca,'#ece0c4','#8a4a3a',orlo='#3f6a7a',seme=304,mani=(.5,.25))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,solone=solone).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
