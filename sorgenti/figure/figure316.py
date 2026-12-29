"""La figura nuova del film prima della tappa 3-16: Johannes Gutenberg.
Volto, barba, cappello di pelo e veste scura da un'incisione tarda: di lui non esiste un ritratto dal vero, l'immagine nasce piu' di cent'anni dopo la sua morte.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
def gutenberg():
    F=Fig();O=V(0,2.45,.03);ca='#e0ad88';cp='#a08a72';ve='#34344a';pe='#6b5140';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'gutenberg','gutenberg-incisione.jpg',cp,'#4a4a42',carne=ca,taglio='corto',collo=.06,largo=.118,uniforme=.96,luce=.30)
    barba(F,O,cp,giu=.56,largo=.200)
    def punte(p):   # la barba scende in due ciocche larghe sul petto
        q=np.abs(p[...,0]);w=.010*np.sin(p[...,0]*70+4*np.sin(p[...,1]*9))+.006*np.sin(p[...,1]*30+p[...,0]*40)
        d=np.minimum(cap(p,(-.05,-.34,.25),(-.12,-.80,.37),.125,.035),cap(p,(.05,-.34,.25),(.10,-.84,.37),.125,.035));return d+w
    attacca(F,'ciocche',punte,(-.32,-.94,.05),(.32,-.18,.54),.0105,O,cp,'pelo')
    t=np.linspace(0,2*np.pi,130);F.add('pelo_cappello',tubo(np.stack([.318*np.sin(t),.225+.045*-np.cos(t),-.040+.322*np.cos(t)],-1)+O,.092+.010*np.sin(np.arange(130)*2.4)+.006*np.sin(np.arange(130)*5.3),16),pe,'pelo','testa')
    b=tornio([(-.02,.30),(.03,.30),(.12,.285),(.17,.23),(.20,.12),(.205,.001)],80,1,1.02,lambda q:.008*np.sin(5*q));F.add('calotta',(b[0]+O+V(0,.255,-.045),b[1]),'#2a2838','velluto','testa')
    PV=[(2.05,.17,0),(1.98,.34,0),(1.86,.46,.005),(1.60,.475,.02),(1.30,.47,.04),(.95,.51,.07),(.55,.56,.10),(.12,.61,.13)]
    v,uv=veste(PV,16,seme=316,sz=.88,nv=140,nu=320,prof_p=.10);F.add('veste',v,ve,'velluto','corpo',uv)
    F.add('gorgiera',tubo(np.stack([.190*np.sin(u*1),2.10-.02*np.cos(u),.02+.185*np.cos(u)],-1),.040+.012*np.sin(np.arange(100)*1.6),10),'#f4eee2','lino','corpo')
    F.add('bavero',tubo(np.stack([.30*np.sin(u),2.005-.05*np.cos(u),.01+.265*np.cos(u)],-1),.060+.007*np.sin(np.arange(100)*2.3),12),pe,'pelo','corpo')
    F.add('cintura',tubo(np.stack([.480*np.sin(u),np.full(100,1.33),.03+.480*.88*np.cos(u)],-1),.024,8),'#5a3a24','cuoio','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.31,1.38,.44),r=(.165,.150,.115),col=ve,mat='velluto',polso=(pe,'pelo'),seme=s+316,manica=1.15,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2018');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,gutenberg=gutenberg).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
