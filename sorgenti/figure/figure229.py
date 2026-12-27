"""La figura nuova del film prima della tappa 2-29: Amerigo Vespucci di Svevia.
Volto e turbante da un'incisione di fine Cinquecento, fatta dopo la sua morte. Colori immaginati.
python3 figure229.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, vespucci nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure202 import PR
def vespucci():
    F=Fig();O=V(0,2.47,.03);ca='#e0b08a';ro='#7a5a8a';bl='#2f5a6a';oro='#d9a441';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'vespucci','vespucci-incisione.jpg','#8a8078','#4a3a2a',carne=ca,taglio='corto',collo=.06,largo=.122,uniforme=.96,luce=.35)
    # turbante: tre giri di stoffa e una punta che ricade
    def giro(k):
        a=np.linspace(0,2*np.pi,110);R=.318-.022*k;return tubo(np.stack([R*np.sin(a),.185+.085*k+.030*np.cos(a+k*2.1)+.016*np.sin(a*2+k),-.050+R*1.05*np.cos(a)],-1)+O,.070+.006*np.sin(a*7+k*2),14)
    F.add('turbante',unisci(*[giro(k) for k in range(3)]),'#efe6d2','lino','testa')
    F.add('cupola',mesh(lambda p:su(ell(p,(0,.30,-.05),(.29,.20,.30)),ell(p,(.10,.50,-.02),(.13,.10,.12)),.10),(-.36,.05,-.42),(.36,.68,.32),.011),'#e4d8bf','lino','testa');vv=F.p['cupola'];vv['v']=vv['v']+O
    v,uv=veste(PR,16,seme=222,sz=.87,nv=140,nu=320,prof_p=.08);F.add('veste',v,ro,'velluto','corpo',uv)
    y=np.linspace(1.96,.60,60);z=np.interp(y,[p[0] for p in PR][::-1],[p[1] for p in PR][::-1])*.88+.045;q=np.stack([np.stack([s*np.full_like(y,.075),y,z],-1) for s in(-1,0,1)],1);vv,tt=griglia(q,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('striscia',(vv,tt),'#d8c9a8','lino','corpo')
    F.add('borchie',unisci(*[palla((0,a,float(np.interp(a,y[::-1],z[::-1]))+.008),.026,9,(1,1,.4)) for a in np.linspace(1.86,.72,8)]),'#2f7a6a','gemma','corpo')
    prof=[(2.05,.19,0),(1.98,.345,0),(1.86,.455,.0),(1.60,.515,.0),(1.25,.56,-.01),(.90,.60,-.03),(.66,.62,-.04)];v2,uv2=veste(prof,14,seme=216,sz=.88,nv=130,nu=300,prof_p=.08);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.66,1.2,1.75,2.0],[.40,.33,.22,.03]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap));tm=tt[k];F.add('manto',(vv,tm),bl,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#d8c9a8','lino','corpo')
    F.add('collo_m',tubo(np.stack([.215*np.sin(u),2.045+.015*np.cos(u),.01+.205*np.cos(u)],-1),.030,10),oro,'oro');F.add('fibbia',palla((0,1.985,.265),.045,12,(1,1,.5)),'#2f7a6a','gemma')
    for s,p in zip((-1,1),(.5,.25)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.140,.125,.085),col='#7a5a8a',mat='lino',polso=(oro,'oro'),seme=s+217,manica=1.1,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2226');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,vespucci=vespucci).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
