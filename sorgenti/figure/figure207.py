"""La figura nuova del film prima della tappa 2-7: Cincinnato.
Nessun ritratto dal vero. Volto dalla statua del Settecento nel parco di Schonbrunn a Vienna, che lo immagina mentre lascia l'aratro. Colori immaginati, mantello rosso come nel quadro di Ribera.
python3 figure207.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, cincinnato nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure202 import antico
def cincinnato():
    F=Fig();O=V(0,2.47,.03);ca='#c98f66';cp='#5a3f28'
    testa_vera(F,tuple(O),'cincinnato','cincinnato-schonbrunn.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.075,largo=.128,uniforme=.95,luce=.4);barba(F,O,cp,giu=.31,largo=.182)
    return antico(F,ca,'#8fa3b8','#b0483a',seme=207,mani=(.25,.6),sc='#4a3424')
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,cincinnato=cincinnato).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
