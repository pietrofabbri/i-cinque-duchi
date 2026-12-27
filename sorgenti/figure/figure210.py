"""La figura nuova del film prima della tappa 2-10: Cornelia, madre dei Gracchi.
Di lei non resta un ritratto sicuro. Il volto viene da un ritratto funebre romano d'Egitto del II secolo, di una donna di cui non si sa il nome: e' un volto vero, ma non il suo. Capelli raccolti ingrigiti, velo e vesti immaginati.
python3 figure210.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, cornelia nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure202 import antico
def cornelia():
    F=Fig();O=V(0,2.47,.03);ca='#e2b48c';cp='#5c5350'
    testa_vera(F,tuple(O),'cornelia','cornelia-fayum.jpg',cp,'#4a3222',carne=ca,taglio='niente',collo=.055,largo=.112,uniforme=.94,luce=.5)
    def chi(p):   # raccolti, con la riga in mezzo e le onde ai lati
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);d=ell(p,(0,.062,-.045),(.306,.325,.330));d=su(d,ell(p,(0,.10,-.36),(.135,.130,.115)),.04)-.009*np.sin(y*48+ax*22);d=np.maximum(d,-.17-y);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)))
        vi=np.maximum(ax-.215,-(p[...,2]-.04));vi=np.maximum(vi,y-(.185-.12*(p[...,0]/.2)**2));return ss(d,vi,.02)+.012*np.exp(-(p[...,0]/.010)**2)*sm(.16,.26,y)
    attacca(F,'capelli',chi,(-.40,-.22,-.54),(.40,.44,.36),.0095,O,cp,'pelo')
    def velo(p):   # il mantello tirato su, sulla nuca
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];R=.375+.05*sm(.0,-.4,y);d=ell(p,(0,.075,-.10),(.372,.365,.415));c=np.sqrt(p[...,0]**2+((p[...,2]+.10)/1.1)**2)-R;d=np.where(y<.06,c,d)-.006*np.sin(a*16+y*5);d=np.maximum(np.abs(d)-.011,p[...,2]-(.03-.16*sm(.05,-.45,y)));return np.maximum(d,-.52-y)
    attacca(F,'velo',velo,(-.50,-.56,-.60),(.50,.50,.10),.0105,O,'#7d5a86','lino')
    for s in(-1,1):attacca(F,'orecc_'+('s' if s<0 else 'd'),lambda p:ell(p,(s*.285,-.13,.02),(.022,.034,.022)),(s*.285-.04,-.18,-.03),(s*.285+.04,-.08,.07),.005,O,'#c99a45','oro')
    return antico(F,ca,'#f0e4cc','#7d5a86',orlo='#c99a45',seme=210,mani=(.3,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,cornelia=cornelia).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
