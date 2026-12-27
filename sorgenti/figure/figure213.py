"""La figura nuova del film prima della tappa 2-13: Catone il Censore.
Volto dal ritratto romano detto Patrizio Torlonia, che spesso si mostra come Catone; non si sa chi sia davvero. Ombre della fotografia alleggerite. Toga bianca con la striscia rossa dei magistrati, colori immaginati.
python3 figure213.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, catone nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def catone():
    F=Fig();O=V(0,2.47,.03);ca='#ddae88';cp='#a8a29a'
    testa_vera(F,tuple(O),'catone','catone-torlonia.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.97,luce=.35)
    return antico(F,ca,'#f3ecdc','#f7f2e6',orlo='#a3304a',seme=213,mani=(.5,.25),toga=True)
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,catone=catone).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
