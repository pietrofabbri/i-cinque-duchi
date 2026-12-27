"""La figura nuova del film prima della tappa 1-25: Ludovico Ariosto (1474-1533), a colori.
Volto dal busto della sua casa a Ferrara. Fronte alta, capelli ricci, barba lunga e sopravveste col collo di pelliccia dal ritratto stampato nell'Orlando furioso del 1532 (Commons, Ludovico_Ariosto_1532.jpg). I colori sono immaginati.
python3 figure25.py scrive figure.pkl e volti.png con borso, paggio, poeta nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
def ricci(F,O,col):   # fronte alta, ricci corti ai lati e dietro
    def g(p):
        a=np.arctan2(p[...,0],p[...,2]);b=np.abs(a);y=p[...,1];d=ell(p,(0,.070,-.045),(.312,.292,.318));d=np.where(y<.06,np.minimum(d,np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.02)**2)-.308),d);fr=.262-.16*sm(.45,.95,b)-.38*sm(1.0,1.55,b);d=np.maximum(d,-(y-fr));d=np.maximum(d,-.17-y);d=np.maximum(d,-ell(p,(0,.06,-.045),(.232,.246,.246)))
        return d+.013*np.sin(a*15+2.2*np.sin(y*24))*np.sin(y*34+2*np.sin(a*9))+.004*np.sin(a*41+y*60)
    attacca(F,'capelli',g,(-.42,-.24,-.44),(.42,.42,.34),.0085,O,col,'pelo')
def poeta():
    F=Fig();O=V(0,2.47,.03);cp='#5d4a3a';ca='#dba984';ve='#3b2f3a';pe='#8a6846'
    testa_vera(F,tuple(O),'ariosto','ariosto-busto-casa.jpg',cp,'#4a3524',carne=ca,taglio='niente',collo=.07,largo=.122,simm=.9,uniforme=.88,luce=.6)
    ricci(F,O,cp);barba(F,O,cp,giu=.43,largo=.208)
    v,uv=veste([(2.05,.17,0),(1.97,.33,0),(1.84,.43,.01),(1.6,.42,.02),(1.36,.41,.04),(1.08,.46,.06),(.60,.52,.08),(.10,.58,.10)],16,seme=251,nv=130,nu=320,sz=.85);F.add('sopravveste',v,ve,'velluto','corpo',uv)
    pr=lambda y,z=0:np.interp(y,[.10,.60,1.08,1.36,1.6,1.84,1.97],[.58,.52,.46,.41,.42,.43,.33])
    y=np.linspace(1.96,.16,44);F.add('camicia',unisci(tubo(np.stack([0*y,y,pr(y)*.85+.012],-1),.060,10)),'#efe6d4','lino','corpo')
    F.add('pelliccia',unisci(*[tubo(np.stack([s*(.115+.05*sm(1.9,1.2,y)),y,np.sqrt(np.maximum(.01,pr(y)**2-.13**2))*.85+.020+.006*np.sin(y*46+s)],-1),.056+0*y.mean(),12) for s in(-1,1)]),pe,'pelo','corpo')
    u=np.linspace(-2.55,2.55,90);F.add('bavero',tubo(np.stack([.235*np.sin(u+np.pi),2.02+.05*np.cos(u)-.02,-.02+.215*np.cos(u+np.pi)],-1),.082,14),pe,'pelo','corpo')
    w=np.linspace(0,2*np.pi,90);F.add('colletto',tubo(np.stack([.155*np.sin(w),2.075+0*w,.03+.150*np.cos(w)],-1),.030,10),'#f3ecdf','lino','corpo');scarpe(F,'#2b211c')
    for s in(-1,1):
        braccio(F,s,(s*.36,1.90,0),(s*.56,1.50,.10),(s*.36,1.38,.44),r=(.150,.140,.085),col=ve,mat='velluto',polso=(pe,'pelo'),seme=252+s,manica=1.12,presa=.45 if s>0 else .15,ms=1.0,carne=ca)
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,poeta=poeta).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
