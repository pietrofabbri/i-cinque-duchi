"""Confucio (film 412). Volto dai «Mezzi busti dei grandi saggi», epoca Yuan (National Palace Museum, Taipei): dipinto circa 1700 anni dopo la sua morte. Cappello grigio, baffi lunghi e barba, veste chiara con scialle."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def confucio():
    F=Fig();O=V(0,2.46,.03);ca='#c98d62';cp='#5a5048'
    testa_vera(F,tuple(O),'confu4','confucio-yuan.jpg',cp,'#2a1c14',carne=ca,taglio='niente',collo=.08,largo=.126,uniforme=.92,luce=.5);calotta_capelli(F,O,cp,fronte=.17,lungo=-.10);sopracciglia(F,O,'#4a423c',.010)
    for s in(-1,1):attacca(F,'baffo_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.03,-.105,.285),(s*.135,-.36,.215),.016,.006),(min(s*.0,s*.2),-.42,.14),(max(s*.0,s*.2),-.05,.33),.005,O,cp,'pelo')
    attacca(F,'barba',lambda p:cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.255,.195),(0,-.66,.215),.052,.014)+.004*np.sin(p[...,0]*170+p[...,1]*10),(-.16,-.72,.08),(.16,-.18,.32),.0062,O,cp,'pelo')
    # cappello morbido di stoffa con il nodo dietro
    def ch(p):
        d=ell(p,(0,.255,-.085),(.255,.125,.245));d=su(d,ell(p,(0,.335,-.13),(.155,.105,.150)),.04);return np.maximum(d+.012*np.sin(p[...,0]*26+p[...,2]*12),-ell(p,(0,.05,-.03),(.262,.262,.290)))
    attacca(F,'cappello',ch,(-.34,.08,-.40),(.34,.50,.22),.0095,O,'#6a7480','lino')
    for s in(-1,1):v,t=tubo([(s*.03,.22,-.32),(s*.09,.10,-.37),(s*.10,-.06,-.36)],np.array([.03,.045,.05]),9);F.add('nastro_'+('s' if s<0 else 'd'),(v+O,t),'#6a7480','lino','testa')
    corpo(F,'#efe7d2',seme=413,carne=ca,cinta='#4a4640',mani=(.3,.3),sc='#2a2420',polso=('#4a4640','lino'),manica=1.8);P=LUNGA
    for s,a,b in((1,-.17,.30),(-1,.17,-.05)):
        y=np.linspace(2.03,1.36,40);x=np.interp(y,[1.36,2.03],[b,a]);r=raggio(P,y)+.02;F.add('bavero_%d'%(s>0),tubo(np.stack([x,y,np.sqrt(np.maximum(.001,r**2-x**2))*.88-.02+.012*(s>0)],-1),.072 if s>0 else np.interp(y,[1.36,1.6,2.03],[.001,.05,.072]),12),'#4a4640','lino','corpo')
    mantello(F,'#8a5f4a',seme=414,apre=.95,orlo='#6a4434',basso=.30)
    return F
if __name__=='__main__':salva(confucio=confucio)
