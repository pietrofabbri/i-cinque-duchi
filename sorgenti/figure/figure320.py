"""La figura nuova del film prima della tappa 3-20: Giovanni Bellini.
Volto dal presunto autoritratto nella Presentazione al Tempio (Venezia, Querini Stampalia), dipinto da giovane. Nel 1514 aveva circa ottant'anni: ricci resi grigi, berretto e toga veneziana immaginati.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure301 import ricci
def bellini():
    F=Fig();O=V(0,2.47,.03);ca='#dba57c';ve='#a83a30';ch='#b9b0a2';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'bellini','bellini-presentazione.jpg',ch,'#33241a',carne=ca,taglio='niente',collo=.055,largo=.116,uniforme=.85,luce=.45)
    g=np.random.default_rng(320);L=[]
    for i in range(210):   # ricci grigi: folti dietro e ai lati, qualcuno sulla fronte
        a=g.uniform(-np.pi,np.pi);h=g.uniform(-.24,.20)
        if abs(a)<1.18 and h<.165:continue
        k=np.sqrt(max(.05,1-((h-.05)/.36)**2));r=.300*k+.015;L.append(palla((r*np.sin(a),h,-.045+r*np.cos(a)),g.uniform(.036,.054),8,(1,.95,1)))
    F.add('ricci',tuple(np.add(v,O) if i==0 else v for i,v in enumerate(unisci(*L))),ch,'pelo','testa')
    b=tornio([(-.05,.300),(0,.318),(.08,.312),(.17,.300),(.22,.25),(.24,.12),(.242,.001)],80,1,1.03,lambda q:.006*np.sin(4*q));F.add('berretto',(b[0]+O+V(0,.215,-.045),b[1]),'#2a2630','velluto','testa')
    PV=[(2.05,.18,0),(1.98,.35,0),(1.86,.46,.005),(1.60,.49,.02),(1.30,.49,.04),(.95,.53,.07),(.55,.58,.10),(.12,.64,.13)]
    v,uv=veste(PV,17,seme=320,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ve,'velluto','corpo',uv)
    F.add('collo',tubo(np.stack([.200*np.sin(u),2.065-.01*np.cos(u),.02+.195*np.cos(u)],-1),.036,10),'#cdd0d2','lino','corpo')
    a_=np.linspace(-.9,.9,40)   # la striscia di stoffa sulla spalla, come i cittadini di Venezia
    y=np.linspace(2.03,.95,50);x=np.interp(y,[.95,1.6,1.98,2.03],[.27,.27,.24,.22]);zq=np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87;S=np.stack([np.stack([x+q,y,np.sqrt(np.maximum(0,zq**2-((x+q)*.87)**2))+.040],-1) for q in np.linspace(-.085,.085,7)],1);vv,tt=griglia(S,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('stola',(vv,tt),'#6f2230','velluto','corpo')
    F.add('cintura',tubo(np.stack([.500*np.sin(u),np.full(100,1.33),.02+.500*.87*np.cos(u)],-1),.022,8),'#2a2126','cuoio','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.31,1.38,.44),r=(.165,.155,.130),col=ve,mat='velluto',polso=('#2a2630','velluto'),seme=s+320,manica=1.15,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2018');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,bellini=bellini).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
