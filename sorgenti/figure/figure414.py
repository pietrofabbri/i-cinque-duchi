"""Moctezuma (film 414). Volto da un'incisione dell'Ottocento, che non e' un ritratto dal vero: non ne esistono. Diadema di turchese a punta e mantello annodato sulla spalla, come lo mostrano i codici dipinti."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def moctezuma():
    F=Fig();O=V(0,2.46,.03);ca='#c98d62';cp='#1e1614'
    testa_vera(F,tuple(O),'mocte42','moctezuma-incisione.jpg',cp,'#1c120e',carne=ca,taglio='niente',collo=.08,largo=.122,uniforme=.97,luce=.35);calotta_capelli(F,O,cp,fronte=.17,lungo=-.30,lati=.215,spesso=.012,mosso=.004);sopracciglia(F,O,cp,.010)
    def dia(p):
        a=np.arctan2(p[...,0],p[...,2]+.05);h=.17+.27*np.exp(-(a/.34)**2);d=np.abs(ell(np.stack([p[...,0],p[...,1]*0,p[...,2]],-1),(0,0,-.05),(.300,1,.306)))-.012;return np.maximum(np.maximum(d,.155-p[...,1]),p[...,1]-h-.08)+.006*np.sin(a*40)*np.sin(p[...,1]*120)
    attacca(F,'diadema',dia,(-.38,.12,-.42),(.38,.56,.34),.0078,O,'#2f9a94','gemma')
    w=np.linspace(0,2*np.pi,60);F.add('fascia',tubo(np.stack([.312*np.sin(w),.170+0*w,-.05+.318*np.cos(w)],-1)+O,.022,8),'#c23a34','cuoio','testa')
    F.add('piume',unisci(*[tubo([tuple(O+V(.30*np.sin(a)*.75,.24,-.24)),tuple(O+V(.42*np.sin(a),.50,-.33)),tuple(O+V(.62*np.sin(a),.62+.16*np.cos(a),-.34))],np.array([.018,.040,.012]),8) for a in np.linspace(-1.25,1.25,11)]),'#3f9a5a','pelo','testa')
    for s in(-1,1):F.add('disco_'+('s' if s<0 else 'd'),palla(tuple(O+V(s*.285,-.07,.02)),.055,16,(.4,1,1)),'#d9a93f','oro','testa')
    P=[(2.05,.17,0),(1.98,.32,0),(1.86,.42,.005),(1.60,.42,.02),(1.36,.40,.04),(1.05,.45,.07),(.62,.50,.10)]
    corpo(F,'#f3e6c8',P=P,seme=414,pieghe=10,carne=ca,man='#f3e6c8',mani=(.3,.3),sc='#c99a45',cinta='#c23a34',polso=('#d9a93f','oro'),manica=.95,prof_p=.04)
    for s in(-1,1):q='piede_'+('s' if s<0 else 'd');F.add('gamba_'+q[-1],tubo([(s*.2,.66,.0),(s*.2,.36,-.01),(s*.2,.10,-.01)],np.array([.120,.118,.075]),18),ca,'pelle' if 0 else 'lino',q);F.add('gambale_'+q[-1],tubo([(s*.2,.42,-.01),(s*.2,.30,-.01)],np.array([.130,.120]),18),'#d9a93f','oro',q)
    mantello(F,'#2f7f8a',P=P,seme=415,apre=.80,largo=.065,orlo='#c23a34',basso=.52)
    F.add('nodo',unisci(palla((.24,1.93,.30),.075,14),tubo([(.24,1.93,.31),(.30,1.80,.40),(.31,1.66,.45)],np.array([.03,.05,.055]),9),tubo([(.24,1.93,.31),(.18,1.80,.41),(.17,1.68,.46)],np.array([.03,.05,.055]),9)),'#2f7f8a','velluto','corpo')
    F.add('bordo_m',unisci(*[palla((np.sin(a)*r*1.0,y,np.cos(a)*r*.89+.02),.022,8) for a in np.linspace(.95,5.33,26) for y,r in((.62,.58),(.74,.565))]),'#f0d79a','oro','corpo')
    collana(F,'#d9a93f',y=1.78,n=13,r=.030,z=.41,w=.20)
    return F
if __name__=='__main__':salva(moctezuma=moctezuma)
