"""Mansa Musa (film 409). Nessun ritratto dal vero: l'Atlante catalano del 1375 lo disegna senza averlo visto, con corona e disco d'oro. Volto preso in prestito da un ritratto del Fayum (Egitto romano), quindi inventato; corona e disco vengono dall'Atlante."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def mansa():
    F=Fig();O=V(0,2.46,.03);ca='#6b442d';cp='#1c1412'
    testa_vera(F,tuple(O),'mansa4','fayum-uomo.jpg',cp,'#1c120e',carne=ca,taglio='niente',collo=.08,largo=.124,uniforme=.97,luce=.55);calotta_capelli(F,O,cp,fronte=.15,lungo=-.05,mosso=.007);sopracciglia(F,O,'#1c1412',.011);baffi(F,O,cp,giu=-.165,largo=.09,sp=.014)
    attacca(F,'barba',lambda p:np.maximum(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.235,.165),(0,-.33,.180),.088,.062)+.006*np.sin(p[...,0]*170)*np.sin(p[...,1]*160),-ell(p,(0,-.150,.300),(.075,.028,.09))),(-.24,-.44,.0),(.24,-.13,.32),.007,O,cp,'pelo')
    turbante(F,O,'#f3ecd8',r=(.325,.120,.320),y=.215,giri=50)
    # corona d'oro a punte
    a=np.linspace(0,2*np.pi,11)[:-1];F.add('corona',unisci(tubo(np.stack([.300*np.sin(u),.300+0*u,-.05+.296*np.cos(u)],-1)+O,.026,10),tubo(np.stack([.292*np.sin(u),.350+0*u,-.05+.288*np.cos(u)],-1)+O,.018,10),*[tubo(np.array([(.294*np.sin(k),.35,-.05+.290*np.cos(k)),(.305*np.sin(k),.475,-.05+.300*np.cos(k))])+O,np.array([.030,.006]),8) for k in a],*[palla(tuple(np.array((.305*np.sin(k),.485,-.05+.300*np.cos(k)))+O),.024,10) for k in a]),'#d9a93f','oro','testa')
    P=[(2.05,.17,0),(1.98,.33,0),(1.86,.46,.005),(1.60,.50,.02),(1.32,.54,.04),(.95,.60,.07),(.55,.64,.10),(.10,.67,.13)]
    corpo(F,'#2f7566',P=P,seme=409,pieghe=14,carne=ca,mani=(.35,.75),sc='#8a4a2c',manica=1.75,polso=('#d9a93f','broccato'))
    F.add('ricamo',unisci(*[tubo(np.stack([w*np.sin(u),1.70+h*np.cos(u),np.sqrt(np.maximum(.01,.47**2-(w*np.sin(u))**2))*.90+.085],-1),.013,7) for w,h in((.20,.24),(.13,.16),(.06,.08))],tubo([(0,2.04,.20),(0,1.86,.44)],.018,8)),'#c98f2f','oro','corpo')
    v=palla((0,0,0),.105,22,(1,1,.35));F.add('disco',(v[0]+V(.36,1.58,.56),v[1]),'#e0b040','oro','corpo')
    return F
if __name__=='__main__':salva(mansa=mansa)
