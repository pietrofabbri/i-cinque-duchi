"""Le figure nuove del film prima della tappa 1-18: Alfonso II d'Este (1533-1597) e Torquato Tasso (1544-1595).
Alfonso: ritratto anonimo in una ghirlanda di fiori: capelli corti, barba castana, gorgiera, giubbone bianco e oro, brache gialle, bastone del comando.
Tasso: ritratto anonimo del Cinquecento, di solito indicato come lui: capelli e barba neri, veste scura con il bavero di pelliccia.
python3 figure18.py scrive figure.pkl e volti.png con borso, paggio, alfonso2, tasso nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca,pelo_
from figure15 import gambe
def barba(F,O,col,giu=.30,largo=.200):   # barba corta che segue la mascella, con i baffi
    def bb(p):
        y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.195,.08),(largo,.140,.185));d=su(d,cap(p,(0,-.23,.18),(0,-giu,.18),.095,.060),.06);d=su(d,cap(q,(.012,-.096,.292),(.105,-.150,.228),.019,.012),.02);d=ss(d,ell(p,(0,-.146,.300),(.055,.015,.07)),.015);d=np.maximum(d,y+.075);d=np.maximum(d,-(p[...,2]-.02)-.1);return d+.005*np.sin(p[...,0]*105+4*np.sin(y*23))+.003*np.sin(p[...,0]*220+y*37)
    attacca(F,'barba',bb,(-.30,-.50,-.12),(.30,-.05,.40),.0090,O,col,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.042,.086,.268),(s*.150,.097,.218),.012,.006)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.05,.18),(max(s*.02,s*.18),.13,.31),.005,O,col,'pelo')
def gorgiera(F,y,r0,r1,h,n=22,col='#f7f2e8'):   # tela inamidata a cannoni
    u=np.linspace(0,2*np.pi,900,endpoint=False);w=u*n;L=[]
    q=np.linspace(0,1,9)[:,None];R=r0+(r1-r0)*q;Y=y+h*np.sin(w)[None]*(.35+.65*q)-.10*q*np.cos(u)[None]*.5;S=np.stack([(R+.012*np.cos(2*w)[None]*q)*np.sin(u)[None],Y,(R+.012*np.cos(2*w)[None]*q)*np.cos(u)[None]*.96+.02],-1);v,t=griglia(np.concatenate([S,S[:,:1]],1),False);n_=normali(v,t);F.add('gorgiera',unisci((v,t),(v-n_*.012,t[:,::-1])),col,'lino','corpo');F.add('orlo_g',tubo(np.concatenate([S[-1],S[-1][:1]]),.009,6),'#e2d9c6','lino','corpo')
def alfonso2():
    F=Fig();O=V(0,2.47,.03);cp='#4a3020';bi='#e9e3d4';gi='#c9983a';ca='#e6b698'
    testa_vera(F,tuple(O),'alfonso2','alfonso2-anonimo.jpg',cp,'#5a4a34',carne=ca,taglio='corto',collo=.07,largo=.124,uniforme=.7,luce=.65);barba(F,O,'#5a3a26')
    gorgiera(F,2.10,.17,.335,.042)
    v,uv=veste([(2.04,.18,0),(1.95,.35,0),(1.82,.435,.01),(1.6,.455,.05),(1.40,.415,.10),(1.30,.37,.11),(1.24,.385,.10)],8,seme=181,nv=120,nu=300,sz=.88);F.add('giubbone',v,bi,'broccato','corpo',uv)
    L=[]
    for x in(-.62,-.31,0,.31,.62):
        yy=np.linspace(1.93,1.30,40);R=np.interp(yy,[1.24,1.30,1.40,1.6,1.82,1.95],[.40,.385,.43,.47,.45,.365]);zc=np.interp(yy,[1.24,1.4,1.6,1.82,1.95],[.10,.10,.05,.01,0]);k=.55+.45*(yy-1.3)/.63;L.append(tubo(np.stack([R*np.sin(x*k),yy,R*.88*np.cos(x*k)+zc*.5],-1),.017,8))
    F.add('galloni',unisci(*L),gi,'oro','corpo');F.add('bottoni',unisci(*[palla((0,1.90-.066*k,float(np.interp(1.90-.066*k,[1.24,1.40,1.6,1.82,1.95],[.42,.455,.460,.415,.335]))),.017,8) for k in range(9)]),'#e9c874','oro','corpo')
    u=np.linspace(0,2*np.pi,100);F.add('cintura',tubo(np.stack([.395*np.sin(u),1.27-.04*np.cos(u),.05+.395*.88*np.cos(u)],-1),.024,8),'#6a3a24','cuoio')
    def br(p):   # brache a palloncino, a strisce
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);a=np.arctan2(q[...,0]-.20,q[...,2]);d=ell(q,(.215,1.03,.03),(.255,.245,.275));return su(d,ell(p,(0,1.14,.03),(.36,.14,.30)),.05)+.011*np.cos(a*13)
    F.add('brache',mesh(br,(-.55,.74,-.32),(.55,1.32,.40),.0125),gi,'velluto','corpo')
    gambe(F,'#efe8da','#efe8da','#2a1d18')
    # mantello corto sulle spalle
    v2,uv2=veste([(2.03,.24,0),(1.95,.42,0),(1.80,.505,.0),(1.4,.55,.0),(1.0,.61,.0),(.80,.64,.0)],11,seme=182,nv=100,nu=300,sz=.90);q=v2[0];a=np.arctan2(q[:,0],q[:,2]);ok=np.abs(a)>1.35;t=v2[1][ok[v2[1]].all(1)];F.add('mantello',unisci((q,t),(q*V(.97,1,.97),t[:,::-1])),'#33283a','velluto','corpo')
    for s in(-1,1):braccio(F,s,(s*.36,1.90,0),(s*.54,1.50,.10),(s*.36,1.34,.42),r=(.155,.130,.080),col='#8f949c',mat='broccato',polso=('#f7f2e8','lino'),seme=s+191,manica=1.1,presa=.8 if s>0 else .2,ms=1.03,carne=ca)
    F.add('bastone',tubo(np.stack([V(.28,1.02,.46)+(V(.42,1.72,.52)-V(.28,1.02,.46))*t_ for t_ in np.linspace(0,1,10)]),.030,12),'#7a4a2a','cuoio','braccio_d');return F
def tasso():
    F=Fig();O=V(0,2.45,.03);cp='#1f1a1a';ve='#2c2a33';ca='#d9a47e';pe='#8a5a34'
    testa_vera(F,tuple(O),'tasso','tasso-wga.jpg',cp,'#3a2a1c',carne=ca,taglio='corto',collo=.06,largo=.120,uniforme=.8,luce=.75);barba(F,O,'#231c1a',giu=.30,largo=.190)
    gorgiera(F,2.09,.165,.235,.024,18)
    v,uv=veste([(2.05,.17,0),(1.97,.33,0),(1.84,.43,.01),(1.6,.44,.02),(1.36,.42,.05),(1.08,.49,.10),(.60,.58,.14),(.07,.66,.18)],16,seme=183,nv=130,nu=300,sz=.87);F.add('veste',v,ve,'velluto','corpo',uv)
    for s in(-1,1):
        yy=np.linspace(1.99,.75,40);R=np.interp(yy,[.6,1.08,1.36,1.6,1.84,1.97],[.60,.51,.44,.46,.45,.35]);x=s*(.16+.05*np.sin((yy-.75)*3));F.add('pelo_'+('s' if s<0 else 'd'),pelo_(np.stack([x,yy,np.sqrt(np.maximum(.004,R**2-x**2))*.88+.03],-1),.075,s+15),pe,'pelo','corpo')
    w=np.linspace(-2.3,2.3,60);F.add('bavero',pelo_(np.stack([.33*np.sin(w+np.pi),1.965+.05*np.cos(w),-.02+.28*np.cos(w+np.pi)],-1),.105,18),pe,'pelo','corpo')
    for s in(-1,1):braccio(F,s,(s*.35,1.90,0),(s*.52,1.50,.10),(s*.30,1.46,.46),r=(.155,.140,.085),col=ve,mat='velluto',polso=('#f3ede0','lino'),seme=s+201,manica=1.2,presa=.45,ms=1.0,carne=ca)
    scarpe(F,'#1f1a1c');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso2=alfonso2,tasso=tasso).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
