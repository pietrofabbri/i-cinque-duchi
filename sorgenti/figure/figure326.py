"""La figura nuova del film prima della tappa 3-26: William Caxton.
Volto inventato: il ritratto che circola nei libri non e' suo. I tratti sono di un cortigiano di Schifanoia. Copricapo e veste sono quelli di un mercante inglese del suo tempo, immaginati.
python3 figure326.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, caxton nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def caxton():
    F=Fig();O=V(0,2.47,.03);ca='#e6b490';ne='#3f6a4a';pe='#8f2f34';ch='#a5673a';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'c4','schifanoia-aprile-palio.jpg',ch,'#5a5648',carne=ca,taglio='niente',collo=.055,largo=.118,uniforme=.75,luce=.65)
    def ciuffi(p):   # capelli grigi, radi e mossi, che scappano dal berretto
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);w=.016*np.sin(q[...,1]*44+q[...,2]*24)
        d=su(ell(q,(.285,.045,-.035),(.060,.165,.130)),ell(q,(.14,-.03,-.235),(.18,.19,.095)),.05);return np.maximum(d,-ell(p,(0,.0,.06),(.232,.40,.25)))+w
    attacca(F,'capelli',ciuffi,(-.42,-.26,-.42),(.42,.26,.16),.0090,O,ch,'pelo')
    # il chaperon inglese: un rotolo di stoffa, la cresta di lato e la falda che scende sulla spalla
    F.add('rotolo',tubo(np.stack([.300*np.sin(u),.205+.045*np.cos(u)*-1+.010*np.sin(u*9),-.045+.315*np.cos(u)],-1)+O,.078+.007*np.sin(u*11),14),pe,'velluto','testa')
    q,t=palla((0,0,0),.26,22,(1,.55,1));q=q+.012*np.sin(q[:,:1]*40);F.add('cupola',(q+O+V(0,.235,-.05),t),pe,'velluto','testa')
    for r in range(4):q,t=palla((0,0,0),.13,14,(.32,1.05,.8));F.add('cresta%d'%r,(q+O+V(.15+.05*r,.335-.03*r,-.10+.07*r),t),pe if r%2 else '#a33d42','velluto','testa')
    y=np.linspace(0,1,60);F.add('falda',tubo(np.stack([-.30-.13*np.sin(y*1.6),.20-.78*y,-.02+.22*y**2],-1)+O,.055+.025*y,12),pe,'velluto','testa')
    PV=[(2.05,.18,0),(1.98,.35,0),(1.86,.47,.005),(1.60,.50,.02),(1.30,.50,.04),(.95,.54,.07),(.55,.59,.10),(.12,.64,.13)]
    v,uv=veste(PV,16,seme=326,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ne,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    y=np.linspace(2.0,.22,70);F.add('apertura',tubo(np.stack([.012*np.sin(y*3),y,zq(y)+.030],-1),.045,10),'#6a4a2c','pelo','corpo')
    F.add('colletto',tubo(np.stack([.200*np.sin(u),2.065-.014*np.cos(u),.015+.195*np.cos(u)],-1),.040,10),ne,'velluto','corpo')
    F.add('sotto',tubo(np.stack([.158*np.sin(u),2.105+.012*np.cos(u),.025+.158*np.cos(u)],-1),.026,10),'#d8d2c4','lino','corpo')
    F.add('cintura',tubo(np.stack([.512*np.sin(u),np.full(100,1.33),.02+.512*.87*np.cos(u)],-1),.022,8),'#17151b','lino','corpo')
    for s,p in zip((-1,1),(.25,.45)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.30,1.38,.44),r=(.175,.165,.140),col=ne,mat='velluto',polso=('#d8d2c4','lino'),seme=s+326,manica=1.18,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,caxton=caxton).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
