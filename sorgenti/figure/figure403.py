"""Qin Shi Huang (film 403). Nessun ritratto del suo tempo. Lineamenti in prestito dal ritratto dell'imperatore Song Taizu, dipinto piu' di mille anni dopo (National Palace Museum, Taipei). Veste nera e copricapo con le file di perle come nei ritratti immaginati piu' tardi: ai suoi tempi non e' certo che li portasse."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def qin():
    F=Fig();O=V(0,2.46,.03);ca='#d9a878';cp='#1f1a1c';oro='#d3a043'
    testa_vera(F,tuple(O),'qin4','song-taizu.jpg',cp,'#2a1c14',carne=ca,taglio='niente',collo=.07,largo=.122,uniforme=.92,luce=.55);calotta_capelli(F,O,cp,fronte=.17,lungo=-.10);sopracciglia(F,O,cp,.013);baffi(F,O,cp,giu=-.215,largo=.115,sp=.015)
    attacca(F,'pizzo',lambda p:cap(p,(0,-.265,.205),(0,-.50,.235),.050,.016)+.004*np.sin(p[...,0]*130+p[...,1]*20),(-.10,-.56,.10),(.10,-.18,.34),.006,O,cp,'pelo')
    # copricapo: cilindro nero, tavola inclinata, fili di perle davanti e dietro
    v,t=tubo([(0,.24,-.05),(0,.44,-.05)],np.array([.225,.205]),40);F.add('cappello',(v+O,t),'#26222c','velluto','testa');F.add('cappello_c',palla(tuple(O+V(0,.44,-.05)),.205,20,(1,.12,1)),'#26222c','velluto','testa')
    L=[]
    for a in np.linspace(-.245,.245,30):L.append(tubo([(a,.500,-.50),(a,.465,.42)],.016,6))
    v,t=unisci(*L);F.add('tavola',(v+O,t),'#2b2632','velluto','testa');F.add('tavola_o',tubo(np.array([(-.265,.50,-.52),(.265,.50,-.52),(.265,.463,.44),(-.265,.463,.44),(-.265,.50,-.52)])+O,.018,8),oro,'oro','testa')
    L=[[],[]]
    for z,y0 in((.43,.455),(-.51,.49)):
        for k,a in enumerate(np.linspace(-.225,.225,8)):
            for j in range(5):L[(j+k)%2].append(palla((a,y0-.028*(j+1),z),.0125,8))
    for i,c in enumerate(('#a3202f','#f0e6cc')):v,t=unisci(*L[i]);F.add('perle%d'%i,(v+O,t),c,'gemma','testa')
    F.add('spillone',tubo(np.array([(-.30,.30,-.05),(.30,.30,-.05)])+O,.014,8),oro,'oro','testa')
    corpo(F,'#2b2730',mat='broccato',seme=403,carne=ca,man='#2b2730',mm='velluto',polso=('#a3202f','velluto'),manica=1.55,cinta='#a3202f',mani=(.35,.35),sc='#a3202f');P=LUNGA
    for s in(-1,1):   # collo incrociato rosso
        y=np.linspace(2.04,1.42,40);x=np.interp(y,[1.42,2.04],[-.10*s,.16*s]);r=raggio(P,y)+.020;F.add('collo_'+('s' if s<0 else 'd'),tubo(np.stack([x,y,np.sqrt(np.maximum(.001,r**2-x**2))*.88+.01+(s>0)*.012],-1),.042,10),'#a3202f' if s>0 else '#c9a24a','velluto','corpo')
    q=np.linspace(0,1,14);S=np.stack([np.stack([(a*(.17+.05*q)),1.26-1.02*q,(raggio(P,1.26-1.02*q)+.035)*.88*np.cos(a*.35)+.02],-1) for a in np.linspace(-1,1,12)],1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];F.add('grembiule',unisci((v,t),(v-V(0,0,.02),t[:,::-1])),'#a3202f','broccato','corpo')
    return F
if __name__=='__main__':salva(qin=qin)
