"""La figura nuova del film prima della tappa 1-26: Giulio Natta (1903-1979), chimico.
Da una fotografia degli anni Sessanta (Commons, Giulio_Natta_1960s2.jpg): capelli bianchi corti, giacca scura, cravatta a righe. I colori sono immaginati.
python3 figure26.py scrive figure.pkl e volti.png con borso, paggio, natta nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure15 import gambe
def natta():
    F=Fig();O=V(0,2.45,.03);ca='#dfab8a';cp='#b9b5ae';gi='#4d525c';sc='#6a2430'
    testa_vera(F,tuple(O),'natta','natta-1960.jpg',cp,'#4a4038',carne=ca,taglio='niente',collo=.07,largo=.122,simm=.9,uniforme=.88,luce=.62)
    def lati(p):   # capelli ai lati e dietro, un velo sopra, fronte libera
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.070,-.050),(.288,.300,.302));lim=.36-.30*sm(1.15,1.75,np.abs(a));d=np.maximum(d,-(y-lim)*1.) if False else d;aperto=.98-.62*sm(.20,.31,y);d=np.maximum(d,(aperto-np.abs(a))*.24);d=np.maximum(d,-.075-y);d=np.maximum(d,-ell(p,(0,.06,-.045),(.225,.24,.24)));return d+.006*np.sin(y*46+5*np.sin(a*5))+.006*np.sin(a*21)
    attacca(F,'capelli',lati,(-.40,-.28,-.42),(.40,.42,.30),.0095,O,cp,'pelo')
    prof=[(2.09,.15,0),(2.01,.29,0),(1.90,.39,.01),(1.68,.40,.03),(1.45,.37,.04),(1.30,.39,.05),(1.10,.44,.06),(.90,.475,.07)]
    v,uv=veste(prof,9,seme=261,sz=.86,nv=130,nu=300,prof_p=.05);F.add('giacca',v,gi,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.150*np.sin(u),2.10+.018*np.cos(u),.02+.148*np.cos(u)],-1),.042,10),'#f6f2ea','lino')
    yy=np.linspace(2.02,.95,60);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])*.86
    def lembo(x0,x1,col,nome,r,y0=2.02,y1=1.40,alza=.012):   # una striscia di stoffa che segue il petto
        y=np.linspace(y0,y1,40);q=np.linspace(-1,1,9);C=np.interp(y,[y1,y0],[x1,x0])[:,None];W=np.interp(y,[y1,(y0+y1)/2,y0],r)[:,None];X=C+q[None]*W;Rr=R(y)[:,None];Z=np.sqrt(np.maximum(.01,Rr**2-(X*.86)**2))+alza*(1.2-q[None]**2*.6)+.02;S=np.stack([X,np.repeat(y[:,None],9,1),Z],-1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];return nome,unisci((v,t),(v-V(0,0,.02),t[:,::-1])),col
    for a in(lembo(0,0,'#f6f2ea','camicia',(.01,.075,.12),2.05,1.55,.012),lembo(0,.01,sc,'cravatta',(.030,.075,.050),2.04,1.52,.045),lembo(-.17,-.02,'#3e424b','risvolto_s',(.015,.085,.05),2.02,1.42,.030),lembo(.17,.02,'#3e424b','risvolto_d',(.015,.085,.05),2.02,1.42,.030)):F.add(a[0],a[1],a[2],'lino' if 'c' in a[0][:1] else 'velluto','corpo')
    F.add('righe',unisci(*[tubo(np.array([V(-.052+.0*k,y,float(R(y))+.075),V(.056,y+.055,float(R(y+.055))+.075)]),.0075,6) for k,y in enumerate(np.linspace(1.60,1.92,6))]),'#e8dcc8','lino','corpo')
    F.add('nodo',palla((0,2.03,.275),.058,16,(1.1,.9,.8)),sc,'velluto','corpo');F.add('bottoni',unisci(*[palla((.03,y,float(R(y))+.035),.021,10,(1,1,.5)) for y in(1.36,1.22,1.08)]),'#23252b','cuoio','corpo')
    gambe(F,'#454a54','#454a54','#1b1819')
    for s in(-1,1):braccio(F,s,(s*.345,1.91,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.140,.125,.085),col=gi,mat='velluto',polso=('#f6f2ea','lino'),seme=s+261,manica=1.12,presa=.35,ms=1.0,carne=ca)
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,natta=natta).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
