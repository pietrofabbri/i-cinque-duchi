"""Ibn al-Haytham (film 419). Nessun ritratto dal vero: volto in prestito da una tavola egiziana del II secolo (Walters Art Museum), quindi inventato. Turbante e veste ampia dai manoscritti arabi miniati, piu' tardi di lui."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def haytham():
    F=Fig();O=V(0,2.46,.03);ca='#c18a62';cp='#241814'
    testa_vera(F,tuple(O),'haytham4','fayum-walters.jpg',cp,'#2e1c12',carne=ca,taglio='niente',collo=.08,largo=.120,uniforme=.94,luce=.55);sopracciglia(F,O,cp,.011);baffi(F,O,cp,giu=-.19,largo=.11,sp=.016)
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.34,.170),.095,.066),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.02,.06),(.150,-.24,.14),.040,.070),.04)+.007*np.sin(p[...,0]*95)*np.sin(p[...,1]*82+1.2),-ell(p,(0,-.150,.300),(.080,.034,.10))),(-.32,-.50,-.06),(.32,.06,.36),.0078,O,cp,'pelo')
    turbante(F,O,'#f4ead2',r=(.385,.185,.375),y=.275,giri=44);F.add('punta_t',palla(tuple(O+V(0,.40,-.02)),.17,20,(1,.75,1)),'#3f6f8a','lino','testa')
    corpo(F,'#3f6f8a',seme=419,pieghe=17,carne=ca,cinta='#8a4a3a',mani=(.5,.35),sc='#6a4a30',manica=1.32,man='#3f6f8a',polso=('#d3a043','oro'));mantello(F,'#7a3f34',seme=420,apre=.60,orlo='#d3a043',largo=.035)
    return F
if __name__=='__main__':salva(haytham=haytham)
