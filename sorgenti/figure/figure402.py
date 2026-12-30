"""Ibn Battuta (film 402). Nessun ritratto dal vero. Lineamenti in prestito da un altro marocchino, l'ambasciatore Abd el-Ouahed ben Messaoud, dipinto a Londra nel 1600 (University of Birmingham). Turbante, velo e mantello da viaggio ricostruiti."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def battuta():
    F=Fig();O=V(0,2.46,.03);ca='#b57a52'
    testa_vera(F,tuple(O),'battuta','ambasciatore-marocco-1600.jpg','#2a1e1a','#3a2418',carne=ca,taglio='niente',collo=.07,largo=.120,uniforme=.85,luce=.55);barba(F,O,'#2f231e',giu=.33,largo=.188)
    turbante(F,O,'#f3ead6',r=(.385,.185,.375))
    attacca(F,'velo',lambda p:np.maximum(np.maximum(ell(p,(0,-.10,-.07),(.345,.42,.345)),-ell(p,(0,-.05,.10),(.262,.40,.42))),p[...,1]-.18)+.007*np.sin(p[...,1]*30+p[...,0]*20),(-.42,-.54,-.44),(.42,.20,.36),.0105,O,'#f3ead6','lino')
    corpo(F,'#efe2c6',seme=402,cinta='#7a4a2c',carne=ca,sc='#8a5a30',mani=(.5,.25));mantello(F,'#2f6a78',seme=403,apre=.62,orlo='#d9a441',mat='lino')
    F.add('borsa',unisci(palla((-.40,1.05,.36),.13,16,(1,1.05,.6)),tubo([(-.40,1.15,.40),(-.2,1.6,.44),(.22,1.98,.24)],.018,8)),'#8a4a28','cuoio','corpo')
    return F
if __name__=='__main__':salva(battuta=battuta)
