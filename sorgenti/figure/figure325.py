"""La figura nuova del film prima della tappa 3-25: Aldo Manuzio.
Volto, berretto nero e capelli grigi dall'affresco nella cappella dei Pio a Carpi, dove Aldo fu maestro dei principi: e' ritenuto il suo ritratto. Il resto della veste e' immaginato.
python3 figure325.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, manuzio nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def manuzio():
    F=Fig();O=V(0,2.47,.03);ca='#ddb088';ne='#2d3340';pe='#23232b';ch='#b3aa98';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'manuzio','manuzio-carpi.jpg',ch,'#5a5648',carne=ca,taglio='niente',collo=.065,largo=.126,uniforme=.9,luce=.5)
    def ciuffi(p):   # capelli grigi, radi e mossi, che scappano dal berretto
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);w=.016*np.sin(q[...,1]*44+q[...,2]*24)
        d=su(ell(q,(.285,.045,-.035),(.060,.165,.130)),ell(q,(.14,-.03,-.235),(.18,.19,.095)),.05);return np.maximum(d,-ell(p,(0,.0,.06),(.232,.40,.25)))+w
    attacca(F,'capelli',ciuffi,(-.42,-.26,-.42),(.42,.26,.16),.0090,O,ch,'pelo')
    b=tornio([(-.055,.302),(.0,.322),(.08,.322),(.15,.300),(.20,.235),(.225,.13),(.230,.001)],90,1,1.04,lambda q:.006*np.sin(5*q));bv=b[0].copy();bv[:,1]-=.075*np.clip(-bv[:,2]/.35,-1,1);F.add('berretto',(bv+O+V(0,.215,-.045),b[1]),pe,'velluto','testa')
    PV=[(2.05,.18,0),(1.98,.35,0),(1.86,.47,.005),(1.60,.50,.02),(1.30,.50,.04),(.95,.54,.07),(.55,.59,.10),(.12,.64,.13)]
    v,uv=veste(PV,16,seme=325,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ne,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    y=np.linspace(2.0,.22,70);F.add('apertura',tubo(np.stack([.012*np.sin(y*3),y,zq(y)+.030],-1),.013,8),'#4c5566','lino','corpo')
    F.add('colletto',tubo(np.stack([.200*np.sin(u),2.065-.014*np.cos(u),.015+.195*np.cos(u)],-1),.040,10),ne,'velluto','corpo')
    F.add('sotto',tubo(np.stack([.158*np.sin(u),2.105+.012*np.cos(u),.025+.158*np.cos(u)],-1),.026,10),'#d8d2c4','lino','corpo')
    F.add('cintura',tubo(np.stack([.512*np.sin(u),np.full(100,1.33),.02+.512*.87*np.cos(u)],-1),.022,8),'#17151b','lino','corpo')
    for s,p in zip((-1,1),(.25,.45)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.30,1.38,.44),r=(.175,.165,.140),col=ne,mat='velluto',polso=('#d8d2c4','lino'),seme=s+325,manica=1.18,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,manuzio=manuzio).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
