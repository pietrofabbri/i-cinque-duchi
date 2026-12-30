"""Vasco da Gama (film 423). Volto da un dipinto del 1838 (Greenwich), che segue i ritratti piu' antichi: berretto scuro, barba castana, collana con la croce, sopravveste rossa."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def vasco():
    F=Fig();O=V(0,2.46,.03);ca='#dfae8a';cp='#4a2c1e'
    testa_vera(F,tuple(O),'vasco4','vasco-1838.jpg',cp,'#3a2a1c',carne=ca,taglio='niente',collo=.08,largo=.124,uniforme=.92,luce=.5);sopracciglia(F,O,cp,.011);calotta_capelli(F,O,cp,fronte=.16,lungo=-.12);baffi(F,O,cp,giu=-.18,largo=.12,sp=.022)
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.42,.185),.105,.066),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.03,.06),(.150,-.25,.14),.046,.076),.04)+.007*np.sin(p[...,0]*95)*np.sin(p[...,1]*82+1.2),-ell(p,(0,-.150,.300),(.080,.030,.10))),(-.32,-.60,-.06),(.32,.05,.38),.0080,O,cp,'pelo')
    w=np.linspace(0,2*np.pi,100);S=np.stack([np.stack([r*np.sin(w)+.05,np.full(100,y)+.05*np.sin(w-.6)*(r>.3)+.012*np.cos(9*w)*(r>.3),r*.96*np.cos(w)],-1) for r,y in((0,.12),(.28,.10),(.42,.07),(.44,.02),(.36,-.03),(.30,-.03))],0);v,t=griglia(S,False);t=t if (normali(v,t)*(v-V(0,-.1,0))).sum()>0 else t[:,::-1];F.add('berretto',(v+O+V(0,.255,-.04),t),'#231f2a','velluto','testa');F.add('spille_b',unisci(*[palla(tuple(O+V(.05+.40*np.sin(a),.315+.05*np.sin(a-.6),-.04+.385*np.cos(a))),.022,10) for a in(-.9,-.3,.3,.9)]),'#d3a043','oro','testa')
    corpo(F,'#4a3a2e',mat='velluto',P=LUNGA,seme=423,pieghe=11,carne=ca,mani=(.35,.4),polso=('#f6f0e2','lino'),man='#2f3350',mm='velluto',cinta='#7a4e34',sc='#2a2018',ms=1.03);mantello(F,'#a5333a',seme=424,apre=.60,orlo='#c8545a',largo=.06,basso=.30);F.add('gorgiera',tubo(np.stack([(.185+.012*np.cos(w*24))*np.sin(w),2.10+0*w,.03+(.180+.012*np.cos(w*24))*np.cos(w)],-1),.040,8),'#f6f0e2','lino','corpo')
    collana(F,'#d3a043',y=1.86,n=17,r=.020,z=.40,w=.22);F.add('croce',unisci(tubo([(0,1.76,.455),(0,1.60,.465)],.020,7),tubo([(-.055,1.70,.460),(.055,1.70,.460)],.020,7)),'#b8232e','gemma','corpo')
    return F
if __name__=='__main__':salva(vasco=vasco)
