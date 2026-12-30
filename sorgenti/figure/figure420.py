"""I due rilevatori del censimento del 1861 (film 420). Persone inventate: i volti sono di due cavalieri dipinti a Palazzo Schifanoia, con basette e abiti dell'Ottocento."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def uno(viso,foto,gi,sc,cp,ca,seme,cil,occ='#4a3a2a',bar=True,foglio=False,**k):
    F=Fig();O=V(0,2.45,.03);testa_vera(F,tuple(O),viso,foto,cp,occ,carne=ca,taglio='niente',collo=.08,largo=.122,uniforme=.92,luce=.5,**k);sopracciglia(F,O,cp,.011);calotta_capelli(F,O,cp,fronte=.20,lungo=-.14,lati=.215)
    if bar:
        for s in(-1,1):attacca(F,'basetta_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.245,-.02,.09),(s*.205,-.20,.13),.036,.052)+.005*np.sin(p[...,1]*110),(min(s*.12,s*.32),-.29,.0),(max(s*.12,s*.32),.06,.24),.0065,O,cp,'pelo')
    baffi(F,O,cp,giu=-.16 if bar else -.13,largo=.12,sp=.022)
    n='#23202a';h=.44 if cil else .20;p=[(.0,.0),(.44,.0),(.45,.02),(.30,.045),(.285,.09),(.285,h),(.30 if cil else .24,h+.03),(.0,h+(.04 if cil else .10))];w=np.linspace(0,2*np.pi,72)
    S=np.stack([np.stack([r*np.sin(w),np.full(72,y)+.02*np.cos(2*w)*(r>.4),r*.98*np.cos(w)],-1) for r,y in p],0);v,t=griglia(S,False);nn=normali(v,t);t=t if (nn*(v-V(0,.15,0)))[:].sum()>0 else t[:,::-1];F.add('cappello',(v+O+V(0,.225,-.04),t),n if cil else '#5a4234','velluto','testa')
    a=np.linspace(0,2*np.pi,60);F.add('nastro',tubo(np.stack([.292*np.sin(a),.31+0*a,-.04+.288*np.cos(a)],-1)+O,.022,8),'#7a2430' if cil else '#2a2024','lino','testa')
    completo(F,gi,sc,ca,carne=ca,gilet='#8a6a3a' if cil else '#4a5a4a',panta='#5a5560',mani=(.45,.55),seme=seme);F.add('borsa',veste([(1.24,.20,.0),(1.20,.23,.0),(.86,.24,.0),(.82,.18,.0)],0,seme=3,sz=.42,nv=30,nu=90)[0],'#7a4a2c','cuoio','corpo') if 0 else None
    if foglio:
        c=V(.02,1.40,.62);F.add("foglio",box4(c),'#fbf6e8','lino','corpo')
    return F
def box4(c):
    x=np.linspace(-.20,.20,8);z=np.linspace(-.14,.14,6);S=np.stack([np.stack([np.full(8,0)+x,np.full(8,.35*b),np.full(8,b)],-1) for b in z],0)+c;v,t=griglia(S,False);n=normali(v,t);t=t if n[:,1].mean()>0 else t[:,::-1];return unisci((v,t),(v-V(0,.012,0),t[:,::-1]))
def censore():return uno('cavaliere','schifanoia-cavalieri.jpg','#3a3440','#7a2430','#6a4a30','#e0ae8a',481,True)
def censore2():return uno('c4','schifanoia-aprile-palio.jpg','#5a4636','#2f4a5a','#2e221c','#d8a27c',486,False,bar=False)
if __name__=='__main__':salva(censore=censore,censore2=censore2)
