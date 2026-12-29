"""La figura nuova del film prima della tappa 3-6: Platone.
Volto da una testa dei Musei Capitolini, copia romana dal ritratto fatto da Silanione. Colori immaginati.
python3 figure306.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, platone nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
from figure301 import ricci
def platone():
    F=Fig();O=V(0,2.47,.03);ca='#cc946c';cp='#a89c90'
    testa_vera(F,tuple(O),'platone','platone-capitolini.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.126,uniforme=.97,luce=.35)
    g=np.random.default_rng(6);L=[]
    for i in range(110):   # ciocche lunghe pettinate in avanti
        a=g.uniform(-np.pi,np.pi);h=g.uniform(-.10,.32)
        if abs(a)<1.05 and h<.205:continue
        k=np.sqrt(max(.03,1-((h-.06)/.32)**2));c=np.array([.300*k*np.sin(a),h,-.045+.314*k*np.cos(a)]);L.append(palla(tuple(c),.050,9,(.62,1.25,.62)))
    F.add('ciocche',tuple(np.add(v,O) if i==0 else v for i,v in enumerate(unisci(*L))),cp,'pelo','testa')
    barba(F,O,cp,giu=.52,largo=.205);L=[]
    for i in range(16):
        a=-1.15+2.3*i/15;u=np.linspace(0,1,14);r=.212-.085*u;y=-.17-(.30-.07*abs(a))*u;L.append(tubo(np.stack([r*np.sin(a*(1-.45*u)),y,.075+r*np.cos(a*(1-.45*u))+.012*np.sin(u*8+i)],-1),.024,8))
    F.add('barba_c',tuple(np.add(v,O) if i==0 else v for i,v in enumerate(unisci(*L))),'#b8ada0','pelo','testa')
    return antico(F,ca,'#e9dfc8','#5a6f52',orlo='#c98a3a',seme=306,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,platone=platone).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
