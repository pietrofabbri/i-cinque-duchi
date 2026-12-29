"""La figura nuova del film prima della tappa 3-7: Belisario.
Volto dal mosaico di San Vitale a Ravenna: l'uomo con la barba accanto a Giustiniano. Che sia Belisario è una tradizione. L'immagine è sfocata per togliere le tessere. Mantello bianco con il riquadro scuro e la spilla, come nel mosaico.
python3 figure307.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, belisario nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure202 import PR
def belisario():
    F=Fig();O=V(0,2.47,.03);ca='#dba981';ro='#efe6d2';bl='#f4ecda';oro='#d9a441';ch='#33272a';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'belisario','belisario-vitale.jpg',ch,'#4a3426',carne=ca,taglio='caschetto',collo=.07,largo=.128,uniforme=.95,luce=.35)
    def ricci(p):   # due masse di ricci sotto le orecchie, frangia corta sulla fronte
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);w=.013*np.sin(q[...,1]*52+q[...,2]*18)*np.sin(q[...,2]*40+q[...,0]*25)
        d=su(ell(q,(.262,-.115,-.055),(.105,.175,.170)),ell(q,(.10,-.10,-.265),(.20,.20,.10)),.06);d=np.maximum(d,-ell(p,(0,-.02,.06),(.215,.40,.25)));return d+w
    attacca(F,'ricci',ricci,(-.42,-.34,-.42),(.42,.12,.18),.0095,O,ch,'pelo')
    v,uv=veste(PR,16,seme=221,sz=.87,nv=140,nu=320,prof_p=.08);F.add('veste',v,ro,'velluto','corpo',uv)
    prof=[(2.05,.19,0),(1.98,.345,0),(1.86,.455,.0),(1.60,.515,.0),(1.25,.56,-.01),(.90,.60,-.03),(.66,.62,-.04)];v2,uv2=veste(prof,14,seme=216,sz=.88,nv=130,nu=300,prof_p=.08);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.66,1.2,1.75,2.0],[.40,.33,.22,.03]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap));tm=tt[k];F.add('manto',(vv,tm),bl,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#cbb894','lino','corpo')
    F.add('collo_m',tubo(np.stack([.215*np.sin(u),2.045+.015*np.cos(u),.01+.205*np.cos(u)],-1),.030,10),'#8a6a4a','lino','corpo')
    x=np.linspace(-.52,-.10,14);yy=np.linspace(1.62,.98,16);Pz=lambda X,Y:np.interp(Y,[.66,.90,1.25,1.60,1.86],[.62,.60,.56,.515,.455])*.88*np.sqrt(np.maximum(.02,1-(X/np.interp(Y,[.66,.90,1.25,1.60,1.86],[.62,.60,.56,.515,.455]))**2))+.030
    X_,Y_=np.meshgrid(x,yy);q=np.stack([X_,Y_,Pz(X_,Y_)],-1);vv,tt=griglia(q,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('riquadro',(vv,tt),'#3a2a4a','velluto','corpo')
    F.add('fibbia',tubo(np.array([[.20,1.98,.37],[.20,1.92,.43],[.21,1.80,.46],[.21,1.72,.45]]),.030,10),oro,'oro','corpo');F.add('fibbia2',unisci(*[palla((.20+.05*k,1.965,.385),.030,9) for k in(-1,0,1)]),oro,'oro','corpo')
    for s,p in zip((-1,1),(.5,.25)):braccio(F,s,(s*.345,1.88,0),(s*.52,1.48,.10),(s*.31,1.38,.44),r=(.140,.125,.085),col=ro,mat='lino',polso=('#3a2a4a','lino'),seme=s+307,manica=1.1,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2226');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,belisario=belisario).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
