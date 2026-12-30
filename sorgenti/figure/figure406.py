"""Gengis Khan (film 406). Volto dal ritratto dell'album degli imperatori Yuan (National Palace Museum, Taipei), dipinto decenni dopo la sua morte: cappello bianco, trecce dietro le orecchie, pizzo."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def gengis():
    F=Fig();O=V(0,2.46,.03);ca='#cf9468';cp='#4a4440'
    testa_vera(F,tuple(O),'gengis4','gengis4.jpg',cp,'#2a1c14',carne=ca,taglio='niente',collo=.08,largo=.128,uniforme=.9,luce=.55);sopracciglia(F,O,'#3a3330',.010);baffi(F,O,'#5a524c',giu=-.200,largo=.105,sp=.012)
    attacca(F,'pizzo',lambda p:cap(np.stack([p[...,0]*.75,p[...,1],p[...,2]],-1),(0,-.255,.200),(0,-.56,.230),.075,.022)+.005*np.sin(p[...,0]*150+p[...,1]*14),(-.14,-.62,.08),(.14,-.17,.34),.006,O,'#6a625c','pelo')
    # cappello di stoffa bianca, con la tesa rialzata e il telo sulla nuca
    attacca(F,'cappello',lambda p:np.maximum(np.minimum(su(ell(p,(0,.20,-.05),(.300,.215,.312)),ell(p,(0,.145,-.05),(.325,.062,.335)),.02),np.maximum(ell(p,(0,-.02,-.17),(.300,.30,.20)),p[...,2]+.10)),np.maximum(-ell(p,(0,.02,-.03),(.262,.285,.300)),-.30-p[...,1])),(-.40,-.34,-.46),(.40,.46,.36),.0100,O,'#f3ecdc','lino')
    for s in(-1,1):
        L=[palla((s*(.285+.012*np.sin(i*1.6)),-.08-.040*i,-.02),.028,10,(1,1.1,1)) for i in range(7)];v,t=unisci(*L,palla((s*.285,-.38,-.02),.020,8));F.add('treccia_'+('s' if s<0 else 'd'),(v+O,t),'#3a3330','pelo','testa')
    corpo(F,'#f0e4c8',seme=406,carne=ca,cinta='#7a4a2c',mani=(.4,.3),sc='#6a3a24',polso=('#a5532f','cuoio'),manica=1.3);P=LUNGA
    y=np.linspace(2.02,1.40,40);x=np.interp(y,[1.40,2.02],[.33,-.12]);r=raggio(P,y)+.018;F.add('allaccio',tubo(np.stack([x,y,np.sqrt(np.maximum(.001,r**2-x**2))*.88+.012],-1),.026,10),'#a5532f','cuoio','corpo')
    mantello(F,'#6a4a34',seme=407,apre=1.05,orlo='#d9cbb0',om='pelo',basso=.30,collo='#d9cbb0')
    return F
if __name__=='__main__':salva(gengis=gengis)
