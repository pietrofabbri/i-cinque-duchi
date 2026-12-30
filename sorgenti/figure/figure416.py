"""Ashoka (film 416). Nessun ritratto dal vero. Volto in prestito dal Bodhisattva Padmapani dipinto ad Ajanta, di sette secoli dopo: quindi inventato; gli occhi, chiusi nel dipinto, sono stati aperti. Turbante e veste dai rilievi di Sanchi."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def ashoka():
    F=Fig();O=V(0,2.46,.03);ca='#a96e48';cp='#1c1412'
    testa_vera(F,tuple(O),'ashoka4','ajanta-padmapani.jpg',cp,'#22140e',carne=ca,taglio='niente',collo=.08,largo=.122,uniforme=.95,luce=.6,pulisci=1.);calotta_capelli(F,O,cp,fronte=.14,lungo=-.10);sopracciglia(F,O,cp,.010);baffi(F,O,cp,giu=-.150,largo=.095,sp=.013)
    turbante(F,O,'#f0d9a6',r=(.355,.150,.345),y=.245,giri=54);F.add('nodo_t',palla(tuple(O+V(.05,.40,.20)),.105,20,(1.1,1,1)),'#f0d9a6','lino','testa');c=O+V(.05,.40,.295);F.add('spilla_o',palla(tuple(c),.040,14,(1,1,.6)),'#d3a043','oro','testa');F.add('spilla',palla(tuple(c+V(0,0,.020)),.022,10),'#a3202f','gemma','testa')
    for s in(-1,1):F.add('orecchino_'+('s' if s<0 else 'd'),unisci(palla(tuple(O+V(s*.268,-.12,.01)),.034,12,(.7,1.2,1)),palla(tuple(O+V(s*.272,-.175,.01)),.020,10)),'#d9a93f','oro','testa')
    corpo(F,'#f3e3bf',seme=416,pieghe=18,carne=ca,cinta='#c23a34',mani=(.4,.35),sc='#7a4a2c',polso=('#d9a93f','oro'),manica=1.0);P=LUNGA;L=[]
    for k in range(6):
        t=np.linspace(0,1,60);yy=2.02-.72*t-.058*k;x=-.28+.66*t+.012*k*np.cos(t*3);r=raggio(P,yy)+.045;L.append(tubo(np.stack([x,yy,np.sqrt(np.maximum(.002,r**2-x**2))*.90+.02],-1),.041,9))
    F.add('scialle',unisci(*L),'#c8622e','lino','corpo');F.add('spalla',tubo([(-.28,2.00,.12),(-.31,2.02,-.04),(-.25,1.90,-.25),(-.17,1.5,-.40),(-.10,.9,-.52)],np.array([.09,.12,.13,.16,.11]),14),'#c8622e','lino','corpo')
    collana(F,'#d9a93f',y=1.90,n=15,r=.030,z=.36,w=.19)
    return F
if __name__=='__main__':salva(ashoka=ashoka)
