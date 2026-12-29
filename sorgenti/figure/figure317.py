"""La figura nuova del film prima della tappa 3-17: Josquin Desprez.
Turbante e veste dalla xilografia stampata nel 1611, l'unica immagine nota. Il disegno e' troppo grosso per leggere il viso: i lineamenti sono di un cortigiano di Schifanoia, quindi il volto e' in parte inventato.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def josquin():
    F=Fig();O=V(0,2.45,.03);ca='#dca782';ve='#7a5a86';tu='#efe4cc';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'c1','schifanoia-marzo.jpg','#6a5a4a','#4a3a28',carne=ca,taglio='corto',collo=.055,largo=.114,uniforme=.75,luce=.65)
    # turbante largo, a pieghe avvolte, con un lembo che scende sulla spalla
    def tb(p):
        x,y,z=p[...,0],p[...,1]-.27,p[...,2]+.05;d=ell(np.stack([x,y,z],-1),(0,0,0),(.455,.225,.430));a=np.arctan2(x,z);d=d+.020*np.sin(y*46+a*2.0+1.2*np.sin(a*2))-.012*np.cos(a*3);d=np.maximum(d,-ell(p,(0,.02,-.02),(.272,.300,.300)));return d
    attacca(F,'turbante',tb,(-.56,-.02,-.56),(.56,.56,.46),.0105,O,tu,'lino')
    lem=lambda p:np.maximum(cap(p,(.36,.20,-.12),(.40,-.42,.02),.105,.075),np.abs(p[...,2]+.10-.22*np.clip(.20-p[...,1],0,1)*.6)-.055)+.007*np.sin(p[...,1]*32+p[...,0]*40)
    attacca(F,'lembo',lem,(.18,-.56,-.32),(.56,.32,.16),.010,O,tu,'lino')
    PV=[(2.05,.17,0),(1.98,.33,0),(1.86,.44,.005),(1.60,.455,.02),(1.30,.45,.04),(.95,.50,.07),(.55,.55,.10),(.12,.60,.13)]
    v,uv=veste(PV,16,seme=317,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ve,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    for s in(-1,1):   # risvolti larghi, come nella xilografia
        y=np.linspace(2.03,1.36,40);x=np.interp(y,[1.36,1.98,2.03],[.03,.17,.18])*s;P=np.stack([x,y,np.sqrt(np.maximum(0,zq(y)**2-(x*.87)**2))+.035],-1);F.add('risvolto_'+('s' if s<0 else 'd'),tubo(P,np.linspace(.060,.030,40),12),'#cfa86a','velluto','corpo')
    F.add('camicia',tubo(np.stack([.158*np.sin(u),2.105+.012*np.cos(u),.025+.158*np.cos(u)],-1),.030,10),'#f3ece0','lino','corpo')
    F.add('cintura',tubo(np.stack([.462*np.sin(u),np.full(100,1.32),.02+.462*.87*np.cos(u)],-1),.022,8),'#4a2a18','cuoio','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.345,1.88,0),(s*.53,1.48,.10),(s*.31,1.38,.44),r=(.160,.145,.110),col=ve,mat='velluto',polso=('#cfa86a','velluto'),seme=s+317,manica=1.12,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2018');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,josquin=josquin).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
