"""La figura nuova del film prima della tappa 2-21: Carlo Magno di Svevia.
Volto, capelli e barba dal busto reliquiario del tesoro di Aquisgrana, verso il 1350: oltre cinquecento anni dopo di lui, quindi non dal vero. Corona e manto semplificati, colori immaginati.
python3 figure221.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, carlo nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure23 import barba
from figure4 import scarpe
from figure11 import attacca
from figure202 import PR
def carlo():
    F=Fig();O=V(0,2.47,.03);ca='#e0b08a';ro='#2f4a86';bl='#8f2f3f';oro='#d9a441';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'carlo','carlo-aquisgrana.jpg','#c9b48a','#4a6a7a',carne=ca,taglio='onde',collo=.06,largo=.122,uniforme=.96,luce=.35);barba(F,O,'#bfa878',giu=.36,largo=.19)
    def corona(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-.215;R=.325+.05*np.clip(y,0,.3);r=np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.04)**2);alto=.085+.075*np.maximum(0,np.cos(a*8))**.7;d=np.maximum(np.abs(r-R)-.013,np.maximum(y-alto,-.045-y));return su(d,np.maximum(np.abs(r-R)-.024,np.abs(y+.025)-.016),.008)
    attacca(F,'corona',corona,(-.42,.14,-.46),(.42,.42,.36),.0082,O,oro,'oro')
    F.add('gemme',unisci(*[palla(tuple(O+V(.352*np.sin(x),.225,-.045+.366*np.cos(x))),.022,9) for x in np.arange(8)*np.pi/4+np.pi/8]),'#2f7a6a','gemma','testa')
    v,uv=veste(PR,16,seme=221,sz=.87,nv=140,nu=320,prof_p=.08);F.add('veste',v,ro,'velluto','corpo',uv)
    y=np.linspace(1.96,.60,60);z=np.interp(y,[p[0] for p in PR][::-1],[p[1] for p in PR][::-1])*.88+.045;q=np.stack([np.stack([s*np.full_like(y,.075),y,z],-1) for s in(-1,0,1)],1);vv,tt=griglia(q,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('striscia',(vv,tt),oro,'oro','corpo')
    F.add('borchie',unisci(*[palla((0,a,float(np.interp(a,y[::-1],z[::-1]))+.008),.026,9,(1,1,.4)) for a in np.linspace(1.86,.72,8)]),'#2f7a6a','gemma','corpo')
    prof=[(2.05,.19,0),(1.98,.345,0),(1.86,.455,.0),(1.60,.515,.0),(1.25,.56,-.01),(.90,.60,-.03),(.66,.62,-.04)];v2,uv2=veste(prof,14,seme=216,sz=.88,nv=130,nu=300,prof_p=.08);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.66,1.2,1.75,2.0],[.40,.33,.22,.03]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap));tm=tt[k];F.add('manto',(vv,tm),bl,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#d8c9a8','lino','corpo')
    F.add('collo_m',tubo(np.stack([.215*np.sin(u),2.045+.015*np.cos(u),.01+.205*np.cos(u)],-1),.030,10),oro,'oro');F.add('fibbia',palla((0,1.985,.265),.045,12,(1,1,.5)),'#2f7a6a','gemma')
    for s,p in zip((-1,1),(.5,.25)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.140,.125,.085),col='#d2743c',mat='lino',polso=(oro,'oro'),seme=s+217,manica=1.1,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2226');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,carlo=carlo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
