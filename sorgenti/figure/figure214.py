"""La figura nuova del film prima della tappa 2-14: Dante.
Volto e veste dall'affresco di Andrea del Castagno (verso il 1450, Uffizi); cappuccio rosso e corona d'alloro come nel ritratto di Botticelli. Di Dante non resta un ritratto fatto dal vero di sicuro: l'affresco e' di oltre un secolo dopo.
python3 figure214.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, dante nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure202 import PR
def dante():
    F=Fig();O=V(0,2.47,.03);ca='#deb28a';ro='#b5605a';bi='#efe6d6';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'dante','dante-castagno.jpg','#4a3a2c','#33291f',carne=ca,taglio='niente',collo=.055,largo=.116,uniforme=.85,luce=.6)
    def cappuccio(p):   # il cappuccio rosso, aperto sul viso, con la coda dietro
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.075,-.055),(.318,.335,.335));c=np.sqrt(p[...,0]**2+((p[...,2]+.055)/1.0)**2)-(.300-.05*sm(-.10,-.34,y));d=np.where(y<.05,c,d);d=np.maximum(d,-.36-y)-.005*np.sin(y*30+a*5)*sm(.10,-.15,y)
        d=np.maximum(d,-(np.where(y<.02,np.sqrt(p[...,0]**2+(p[...,2]+.05)**2)-.262,ell(p,(0,.045,-.045),(.262,.268,.268)))));vi=np.maximum(np.abs(p[...,0])-.222,-(p[...,2]-.03));vi=np.maximum(vi,y-(.195-.10*(p[...,0]/.2)**2));return ss(d,vi,.02)
    attacca(F,'cappuccio',cappuccio,(-.40,-.40,-.46),(.40,.46,.36),.0092,O,'#b5332c','velluto')
    for s in(-1,1):   # la corona d'alloro
        L=[]
        for r in range(2):
            for k in range(9):
                x=s*(.10+.27*k+.12*r);R=.328+.012*r;c=O+V(R*np.sin(x),.205+.035*r-.055*(1-np.cos(x))/2+.018*(-1)**k,-.055+R*1.05*np.cos(x));q,t=palla((0,0,0),.056,9,(1.0,.42,.24));g=x+s*.35;z=.45*(-1)**k*s;q=np.stack([q[:,0]*np.cos(z)-q[:,1]*np.sin(z),q[:,0]*np.sin(z)+q[:,1]*np.cos(z),q[:,2]],-1);q=np.stack([q[:,0]*np.cos(g)+q[:,2]*np.sin(g),q[:,1],-q[:,0]*np.sin(g)+q[:,2]*np.cos(g)],-1);L.append((q+c,t))
        F.add('alloro_'+('s' if s<0 else 'd'),unisci(*L),'#4a7a3a','cuoio','testa')
    for s in(-1,1):F.add('soggolo_'+('s' if s<0 else 'd'),tubo(np.array([O+V(s*.268,.13,.06),O+V(s*.270,-.02,.07),O+V(s*.235,-.17,.09),O+V(s*.150,-.275,.12),O+V(s*.03,-.31,.14)]),.017,8),bi,'lino','testa')
    v,uv=veste(PR,17,seme=214,sz=.88,nv=140,nu=320,prof_p=.09);F.add('veste',v,ro,'velluto','corpo',uv)
    F.add('camicia',tubo(np.stack([.165*np.sin(u),2.055+.014*np.cos(u),.02+.160*np.cos(u)],-1),.020,8),bi,'lino');F.add('collo_v',tubo(np.stack([.195*np.sin(u),2.030+.016*np.cos(u),.015+.190*np.cos(u)],-1),.030,9),ro,'velluto')
    for k in range(5):F.add(f'bott{k}',palla((0,1.90-.085*k,.345+.020*k),.018,8),'#7f2c26','cuoio','corpo')
    for s,p in zip((-1,1),(.5,.25)):braccio(F,s,(s*.345,1.90,0),(s*.52,1.50,.10),(s*.32,1.40,.43),r=(.150,.150,.120),col=ro,mat='velluto',polso=('#7f8fb8','lino'),seme=s+215,manica=1.15,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2f3a34');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,dante=dante).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
