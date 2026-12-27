"""La figura nuova del film prima della tappa 2-16: Archita di Taranto.
Volto e copricapo da un busto di bronzo del Museo archeologico di Napoli, che per alcuni e' Archita e per altri Pitagora. Colori immaginati.
python3 figure216.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, archita nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure11 import attacca
from figure202 import antico
def archita():
    F=Fig();O=V(0,2.47,.03);ca='#cf9a70';cp='#3f3028'
    testa_vera(F,tuple(O),'archita','archita-napoli.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35);barba(F,O,cp,giu=.44,largo=.195)
    def fascia(p):   # il copricapo avvolto del busto
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-.215+.05*(1-np.cos(a))/2;r=np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.04)**2);d=np.sqrt(((r-.300)/.85)**2+y**2)-.088-.008*np.sin(a*7+y*30);return su(d,ell(p,(0,.20,-.05),(.290,.215,.300)),.03)
    attacca(F,'copricapo',fascia,(-.46,.02,-.50),(.46,.46,.42),.0092,O,'#c9824a','lino')
    return antico(F,ca,'#e9dcc0','#3f7f8a',orlo='#d9a441',seme=216,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,archita=archita).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
