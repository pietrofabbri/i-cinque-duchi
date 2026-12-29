"""La figura nuova del film prima della tappa 3-19: Erasmo da Rotterdam.
Volto, berretto nero, capelli grigi e veste con la pelliccia dal ritratto di Hans Holbein il Giovane, 1523 (National Gallery, Londra). Dipinto dal vero.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def erasmo():
    F=Fig();O=V(0,2.47,.03);ca='#e6b896';ne='#2b2831';pe='#a8703c';ch='#a39a86';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'erasmo','erasmo-holbein.jpg',ch,'#5a5648',carne=ca,taglio='niente',collo=.055,largo=.108,uniforme=.85,luce=.45)
    def ciuffi(p):   # capelli grigi che escono dal berretto, sopra e dietro le orecchie
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);w=.010*np.sin(q[...,1]*60+q[...,2]*30)
        d=su(ell(q,(.268,.035,-.045),(.052,.135,.120)),ell(q,(.14,-.02,-.235),(.17,.17,.085)),.05);return np.maximum(d,-ell(p,(0,.0,.06),(.225,.40,.25)))+w
    attacca(F,'capelli',ciuffi,(-.38,-.24,-.40),(.38,.24,.16),.0090,O,ch,'pelo')
    b=tornio([(-.075,.298),(-.02,.330),(.06,.350),(.14,.356),(.20,.335),(.235,.26),(.25,.13),(.252,.001)],90,1,1.04,lambda q:.008*np.sin(4*q)+.006*np.sin(9*q));bv=b[0].copy();bv[:,1]-=.055*np.clip(-bv[:,2]/.35,-1,1);F.add('berretto',(bv+O+V(0,.215,-.045),b[1]),ne,'velluto','testa')
    PV=[(2.05,.18,0),(1.98,.35,0),(1.86,.47,.005),(1.60,.50,.02),(1.30,.50,.04),(.95,.54,.07),(.55,.59,.10),(.12,.64,.13)]
    v,uv=veste(PV,16,seme=319,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ne,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    g=np.random.default_rng(319)
    for s in(-1,1):   # il risvolto di pelliccia scende fino ai piedi
        y=np.linspace(2.04,.22,90);x=np.interp(y,[.22,1.30,1.75,1.98,2.04],[.085,.065,.10,.185,.19])*s;P=np.stack([x,y,np.sqrt(np.maximum(0,zq(y)**2-(x*.87)**2))+.030],-1);F.add('pelliccia_'+('s' if s<0 else 'd'),tubo(P,.066+.008*np.sin(np.arange(90)*2.2),12),pe,'pelo','corpo')
    a=np.linspace(.70,2*np.pi-.70,90);F.add('bavero',tubo(np.stack([.245*np.sin(a),2.075-.035*np.cos(a),.225*np.cos(a)],-1),.066+.007*np.sin(np.arange(90)*2.3),12),pe,'pelo','corpo')
    F.add('sotto',tubo(np.stack([.158*np.sin(u),2.105+.012*np.cos(u),.025+.158*np.cos(u)],-1),.026,10),'#3a3540','lino','corpo')
    F.add('cintura',tubo(np.stack([.512*np.sin(u),np.full(100,1.33),.02+.512*.87*np.cos(u)],-1),.022,8),'#17151b','lino','corpo')
    for s,p in zip((-1,1),(.25,.45)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.30,1.38,.44),r=(.175,.165,.140),col=ne,mat='velluto',polso=(pe,'pelo'),seme=s+319,manica=1.18,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,erasmo=erasmo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
