"""Hammurabi (film 422). L'unico ritratto sicuro e' il rilievo della stele, piccolo e di profilo: copricapo tondo con il bordo spesso, barba lunga, veste che lascia una spalla libera. Il volto di fronte e' inventato, partendo dal busto detto di Solone."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def hammurabi():
    F=Fig();O=V(0,2.46,.03);ca='#bd845a';cp='#231814'
    testa_vera(F,tuple(O),'solone','solone-napoli.jpg',cp,'#2c1a10',carne=ca,taglio='niente',collo=.08,largo=.126,uniforme=.96,luce=.5);sopracciglia(F,O,cp,.013);calotta_capelli(F,O,cp,fronte=.12,lungo=-.18)
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.58,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.62,.215),.108,.090),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.04,.06),(.150,-.26,.14),.048,.080),.04)+.013*np.sin(p[...,1]*88)+.007*np.sin(p[...,0]*90),-ell(p,(0,-.150,.300),(.076,.028,.10))),(-.32,-.80,-.06),(.32,.04,.42),.0082,O,cp,'pelo');baffi(F,O,cp,giu=-.18,largo=.11,sp=.022)
    F.add('copricapo',palla(tuple(O+V(0,.16,-.04)),.322,40,(1,.88,1.02)),'#d9c49a','lino','testa');w=np.linspace(0,2*np.pi,80);F.add('bordo_c',tubo(np.stack([.338*np.sin(w),.185+.010*np.cos(w),-.04+.348*np.cos(w)],-1)+O,.056,12),'#e8d6ae','lino','testa')
    corpo(F,'#c9a262',seme=422,pieghe=20,carne=ca,cinta='#7a3f2c',mani=(.55,.35),sc='#6a4630',man=ca,mm='lino',polso=('#d3a043','oro'),manica=.80);P=LUNGA;L=[]
    for k in range(7):
        t=np.linspace(0,1,60);yy=2.02-.78*t-.066*k;x=-.30+.70*t+.012*k*np.cos(t*3);r=raggio(P,yy)+.045;L.append(tubo(np.stack([x,yy,np.sqrt(np.maximum(.002,r**2-x**2))*.90+.02],-1),.045,9))
    F.add('drappo',unisci(*L),'#8f3a34','lino','corpo');F.add('spalla',tubo([(-.30,2.00,.12),(-.33,2.02,-.04),(-.26,1.90,-.26),(-.18,1.5,-.42),(-.10,.8,-.54)],np.array([.10,.13,.14,.17,.12]),14),'#8f3a34','lino','corpo');F.add('frangia',unisci(*[palla((x,.13,z),.022,6,(.8,2.2,.8)) for x,z in [(np.sin(a)*.62,.13+.55*np.cos(a)) for a in np.linspace(0,6.28,54)]]),'#8f3a34','lino','corpo')
    collana(F,'#d3a043',y=1.98,n=13,r=.024,z=.27,w=.17)
    return F
if __name__=='__main__':salva(hammurabi=hammurabi)
