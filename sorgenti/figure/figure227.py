"""La figura nuova del film prima della tappa 2-27: Giustiniano.
Volto, corona con i pendenti, fibbia e mantello porpora dal mosaico di San Vitale a Ravenna, fatto mentre lui era vivo. Il mosaico e' stilizzato: la foto e' stata sfocata per togliere le tessere.
python3 figure227.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, giustiniano nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure202 import PR
def giustiniano():
    F=Fig();O=V(0,2.47,.03);ca='#e0b08a';ro='#efe6d2';bl='#5a2f3a';oro='#d9a441';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'giustiniano','giustiniano-vitale.jpg','#3a2a22','#4a3426',carne=ca,taglio='corto',collo=.06,largo=.122,uniforme=.96,luce=.35)
    def corona(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-.215;R=.325+.05*np.clip(y,0,.3);r=np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.04)**2);alto=.11;d=np.maximum(np.abs(r-R)-.013,np.maximum(y-alto,-.045-y));return su(d,np.maximum(np.abs(r-R)-.024,np.abs(y+.025)-.016),.008)
    attacca(F,'corona',corona,(-.42,.14,-.46),(.42,.42,.36),.0082,O,oro,'oro')
    F.add('gemme',unisci(*[palla(tuple(O+V(.352*np.sin(x),.225,-.045+.366*np.cos(x))),.022,9) for x in np.arange(8)*np.pi/4+np.pi/8]),'#2f7a6a','gemma','testa')
    F.add('perle',unisci(*[palla(tuple(O+V(.350*np.sin(x),yy,-.045+.364*np.cos(x))),.015,8) for x in np.arange(26)*np.pi/13 for yy in(.185,.300)]),'#f7f0dc','gemma','testa')
    F.add('pendenti',unisci(*[palla(tuple(O+V(s*.318,.13-.052*k,.075+dz)),.021 if k<3 else .028,8) for s in(-1,1) for dz in(-.035,.035) for k in range(4)]),'#f7f0dc','gemma','testa')
    v,uv=veste(PR,16,seme=221,sz=.87,nv=140,nu=320,prof_p=.08);F.add('veste',v,ro,'velluto','corpo',uv)
    y=np.linspace(1.96,.60,60);z=np.interp(y,[p[0] for p in PR][::-1],[p[1] for p in PR][::-1])*.88+.045;q=np.stack([np.stack([s*np.full_like(y,.075),y,z],-1) for s in(-1,0,1)],1);vv,tt=griglia(q,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('striscia',(vv,tt),oro,'oro','corpo')
    F.add('borchie',unisci(*[palla((0,a,float(np.interp(a,y[::-1],z[::-1]))+.008),.026,9,(1,1,.4)) for a in np.linspace(1.86,.72,8)]),'#2f7a6a','gemma','corpo')
    prof=[(2.05,.19,0),(1.98,.345,0),(1.86,.455,.0),(1.60,.515,.0),(1.25,.56,-.01),(.90,.60,-.03),(.66,.62,-.04)];v2,uv2=veste(prof,14,seme=216,sz=.88,nv=130,nu=300,prof_p=.08);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.66,1.2,1.75,2.0],[.40,.33,.22,.03]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap));tm=tt[k];F.add('manto',(vv,tm),bl,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#8a5a4a','lino','corpo')
    F.add('collo_m',tubo(np.stack([.215*np.sin(u),2.045+.015*np.cos(u),.01+.205*np.cos(u)],-1),.030,10),oro,'oro');F.add('fibbia',palla((.20,1.90,.36),.085,14,(1,1,.4)),'#c8553d','gemma');F.add('orlo_f',unisci(*[palla((.20+.105*np.cos(x),1.90+.105*np.sin(x),.355),.024,8) for x in np.arange(10)*np.pi/5]),'#f7f0dc','gemma')
    for s,p in zip((-1,1),(.5,.25)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.140,.125,.085),col='#efe6d2',mat='lino',polso=(oro,'oro'),seme=s+217,manica=1.1,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2226');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,giustiniano=giustiniano).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
