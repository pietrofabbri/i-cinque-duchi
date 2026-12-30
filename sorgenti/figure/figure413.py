"""Ipazia (film 413). Nessun ritratto. Volto in prestito da un ritratto del Fayum (Egitto romano) di una donna sconosciuta, quindi inventato; capelli e veste sono di quel tempo e di quel luogo."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def ipazia():
    F=Fig();O=V(0,2.46,.03);ca='#d9a680';cp='#2e2019'
    testa_vera(F,tuple(O),'ipazia4','fayum-donna.jpg',cp,'#2a1a12',carne=ca,taglio='niente',collo=.06,largo=.114,uniforme=.95,luce=.45);sopracciglia(F,O,cp,.009)
    def ch(p):
        d=ell(p,(0,.075,-.055),(.300,.305,.305));vi=np.maximum(np.abs(p[...,0])-(.195-.3*np.maximum(0,p[...,1]-.05)),-(p[...,2]-.02));vi=np.maximum(vi,p[...,1]-.125);d=ss(d,vi,.025);d=np.maximum(d,-.17-p[...,1]);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));a=np.arctan2(p[...,0],p[...,2]);return d+.008*np.sin(p[...,1]*70+5*np.sin(a*5))*np.sin(a*16)
    attacca(F,'capelli',ch,(-.42,-.24,-.44),(.42,.44,.36),.0088,O,cp,'pelo')
    F.add('crocchia',palla(tuple(O+V(0,.10,-.38)),.125,20,(1.05,1,.85)),cp,'pelo','testa');w=np.linspace(-1.75,1.75,50);F.add('nastro',tubo(np.stack([.300*np.sin(w),.205-.02*np.cos(w),-.055+.306*np.cos(w)],-1)+O,.016,8),'#c99a45','oro','testa')
    for s in(-1,1):F.add('orecchino_'+('s' if s<0 else 'd'),unisci(palla(tuple(O+V(s*.262,-.115,.0)),.018,8),palla(tuple(O+V(s*.265,-.155,.0)),.024,10)),'#d9a93f','oro','testa')
    P=[(2.05,.16,0),(1.98,.29,0),(1.86,.375,.005),(1.60,.375,.02),(1.36,.335,.03),(1.0,.45,.07),(.55,.54,.10),(.08,.60,.13)]
    corpo(F,'#f3ecdc',P=P,seme=413,pieghe=22,carne=ca,cinta='#c99a45',mani=(.35,.65),sc='#9a6a3f',manica=1.35,prof_p=.06)
    # mantello di lana passato sulla spalla sinistra
    y=np.linspace(1.99,1.18,60);L=[]
    for k in range(7):
        t=np.linspace(0,1,60);yy=2.02-.70*t-.060*k;x=-.27+.62*t+.012*k*np.cos(t*3);r=raggio(P,yy)+.045;L.append(tubo(np.stack([x,yy,np.sqrt(np.maximum(.002,r**2-x**2))*.90+.02],-1),.043,9))
    F.add('drappo',unisci(*L),'#3f7a8a','lino','corpo');F.add('spalla',tubo([(-.27,2.00,.12),(-.30,2.02,-.04),(-.24,1.90,-.24),(-.16,1.5,-.36),(-.10,.9,-.46)],np.array([.10,.13,.14,.17,.12]),14),'#3f7a8a','lino','corpo')
    collana(F,'#4f8a5a',y=1.94,mat='perla',n=15,r=.022,z=.335,w=.17)
    return F
if __name__=='__main__':salva(ipazia=ipazia)
