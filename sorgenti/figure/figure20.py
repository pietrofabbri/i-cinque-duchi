"""La figura nuova del film prima della tappa 1-20: Giovanni Boldini (1842-1931), pittore.
Dal suo autoritratto del 1892: stempiato, capelli scuri ai lati, baffi all'insu', barbetta corta, colletto bianco alto, cravatta blu scura, giacca grigia. La tavolozza e il pennello sono aggiunti.
python3 figure20.py scrive figure.pkl e volti.png con borso, paggio, boldini nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure15 import gambe
def boldini():
    F=Fig();O=V(0,2.42,.03);ca='#e2ae90';cp='#2c211d';gi='#77706a';sc='#262a3c'
    testa_vera(F,tuple(O),'boldini','boldini-autoritratto-1892.jpg',cp,'#4a3a2c',carne=ca,taglio='niente',collo=.06,largo=.122,uniforme=.75,luce=.75)
    def lati(p):   # capelli ai lati e dietro, un velo sopra, fronte libera
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.070,-.050),(.288,.300,.302));lim=.36-.30*sm(1.15,1.75,np.abs(a));d=np.maximum(d,-(y-lim)*1.) if False else d;aperto=1.02+.32*sm(.05,.30,y);d=np.maximum(d,(aperto-np.abs(a))*.24);d=np.maximum(d,-.20-y);d=np.maximum(d,-ell(p,(0,.06,-.045),(.225,.24,.24)));return d+.006*np.sin(y*46+5*np.sin(a*5))+.006*np.sin(a*21)
    attacca(F,'capelli',lati,(-.40,-.28,-.42),(.40,.42,.30),.0095,O,cp,'pelo')
    def baffi(p):
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);d=su(cap(q,(.012,-.103,.292),(.085,-.118,.262),.021,.015),cap(q,(.085,-.118,.262),(.150,-.080,.225),.014,.005),.012);return d+.002*np.sin(p[...,0]*260+p[...,1]*160)
    attacca(F,'baffi',baffi,(-.19,-.17,.16),(.19,-.04,.34),.0055,O,'#3a2a22','pelo')
    attacca(F,'barba',lambda p:ss(np.maximum(su(ell(p,(0,-.232,.190),(.090,.075,.105)),cap(p,(0,-.25,.235),(0,-.325,.235),.040,.014),.03),p[...,1]+.176),ell(p,(0,-.165,.300),(.055,.012,.06)),.01)+.0035*np.sin(p[...,0]*170+3*np.sin(p[...,1]*40)),(-.16,-.38,.04),(.16,-.12,.34),.006,O,'#4a362a','pelo')
    prof=[(2.09,.15,0),(2.01,.29,0),(1.90,.39,.01),(1.68,.40,.03),(1.45,.37,.04),(1.30,.39,.05),(1.10,.44,.06),(.90,.475,.07)]
    v,uv=veste(prof,9,seme=211,sz=.86,nv=130,nu=300,prof_p=.05);F.add('giacca',v,gi,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.150*np.sin(u),2.10+.018*np.cos(u),.02+.148*np.cos(u)],-1),.042,10),'#f6f2ea','lino')
    yy=np.linspace(2.02,.95,60);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])*.86
    def lembo(x0,x1,col,nome,r,y0=2.02,y1=1.40,alza=.012):   # una striscia di stoffa che segue il petto
        y=np.linspace(y0,y1,40);q=np.linspace(-1,1,9);C=np.interp(y,[y1,y0],[x1,x0])[:,None];W=np.interp(y,[y1,(y0+y1)/2,y0],r)[:,None];X=C+q[None]*W;Rr=R(y)[:,None];Z=np.sqrt(np.maximum(.01,Rr**2-(X*.86)**2))+alza*(1.2-q[None]**2*.6)+.02;S=np.stack([X,np.repeat(y[:,None],9,1),Z],-1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];return nome,unisci((v,t),(v-V(0,0,.02),t[:,::-1])),col
    for a in(lembo(0,0,'#f6f2ea','camicia',(.01,.075,.12),2.05,1.55,.012),lembo(0,.01,sc,'cravatta',(.030,.075,.050),2.04,1.52,.045),lembo(-.17,-.02,'#6a635e','risvolto_s',(.015,.085,.05),2.02,1.42,.030),lembo(.17,.02,'#6a635e','risvolto_d',(.015,.085,.05),2.02,1.42,.030)):F.add(a[0],a[1],a[2],'lino' if 'c' in a[0][:1] else 'velluto','corpo')
    F.add('nodo',palla((0,2.03,.275),.058,16,(1.1,.9,.8)),sc,'velluto','corpo');F.add('bottoni',unisci(*[palla((.03,y,float(R(y))+.035),.021,10,(1,1,.5)) for y in(1.36,1.22,1.08)]),'#3a322e','cuoio','corpo')
    F.add('fazzoletto',unisci(*[palla((.215+dx,1.77,float(R(1.77))*.86+.052),.028,10,(1,1.1,.5)) for dx in(-.03,0,.03)]),'#f6f2ea','lino','corpo')
    gambe(F,'#5b5550','#5b5550','#1f1a1a')
    for s in(-1,1):braccio(F,s,(s*.345,1.91,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.140,.125,.085),col=gi,mat='velluto',polso=('#f6f2ea','lino'),seme=s+211,manica=1.12,presa=.75 if s>0 else .35,ms=1.0,carne=ca)
    a,b_=V(.32,1.22,.50),V(.40,1.80,.62);F.add('pennello',tubo(np.stack([a+(b_-a)*t for t in np.linspace(0,1,12)]),.013,8),'#a8743c','cuoio','braccio_d');F.add('setole',palla(tuple(b_+V(.006,.04,.008)),.024,10,(1,1.9,1)),'#7a4a8a','pelo','braccio_d')
    tv=mesh(lambda p:ss(np.maximum(np.hypot((p[...,0]+.36)/1.35,p[...,2]-.60)-.19,np.abs(p[...,1]-1.46)-.012),np.hypot(p[...,0]+.22,p[...,2]-.50)-.035,.01),(-.68,1.42,.36),(-.05,1.50,.84),.010);F.add('tavolozza',tv,'#b5814e','cuoio','braccio_s')
    F.add('colori',unisci(*[palla((-.36+.20*np.cos(w),1.482,.60+.145*np.sin(w)),.030,10,(1.2,.5,1)) for w in(.2,1.0,1.8,2.6,3.4)]),'#f3ede0','lino','braccio_s');F.add('colori2',unisci(*[palla((-.36+.12*np.cos(w),1.482,.60+.08*np.sin(w)),.026,10,(1.2,.5,1)) for w in(.6,2.2)]),'#a3202f','lino','braccio_s');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,boldini=boldini).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
