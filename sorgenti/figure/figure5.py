"""La figura nuova del film prima della tappa 1-5: Bartolomeo Chiozzi, ingegnere delle acque (1671-1741).
Di lui non esiste un ritratto dal vero. Volto immaginato, invecchiato; veste da casa e berretto come gli studiosi di inizio Settecento.
python3 figure5.py scrive figure.pkl e volti.png con borso, paggio, guido, chiozzi nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import guido,scarpe
def chiozzi(viso='corte',foto='schifanoia-aprile-dettaglio.jpg'):
    F=Fig();O=V(0,2.47,.03);cc='#9b958c';ab='#35503f';fo='#8f3b2c'
    testa_vera(F,tuple(O),viso,foto,cc,'#4a4338',carne='#dfb08e',taglio='niente',collo=.05,largo=.118,uniforme=.6,luce=.65)
    # capelli grigi, corti, solo sotto il berretto
    def cap_(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];st=.005*np.sin(a*36+3*np.sin(y*12))+.003*np.sin(a*71);giu=-.15-.03*np.sin(a*9);d=np.maximum(np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.02)**2)-.305,np.maximum(giu-y,y-.16));ap=np.maximum(np.abs(p[...,0])-.262,-(p[...,2]-.02));d=ss(d,ap,.02);d=np.maximum(d,-ell(p,(0,.0,-.045),(.262,.40,.262)));return d+st
    F.add('capelli',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(cap_,(-.42,-.26,-.42),(.42,.24,.36),.0095))),cc,'pelo','testa')
    for s in(-1,1):
        F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.040,.078,.268),(s*.150,.090,.218),.017,.008)+.0025*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.17),(max(s*.02,s*.18),.13,.31),.005))),cc,'pelo','testa')
    # berretto da casa, morbido, con il bordo rivoltato
    def ber(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.20,-.05),(.318,.235,.322));d=su(d,ell(p,(.10,.37,-.13),(.18,.11,.18)),.12);d=np.maximum(d,.135-y);d=np.maximum(d,-ell(p,(0,.10,-.045),(.285,.24,.29)));return d+.006*np.sin(a*9+y*14)
    F.add('berretto',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(ber,(-.42,.10,-.46),(.42,.56,.36),.0100))),fo,'lino','testa')
    u=np.linspace(0,2*np.pi,100);F.add('bordo',tubo(np.stack([.316*np.sin(u),O[1]+.150+.012*np.sin(u*3),O[2]-.045+.325*np.cos(u)],-1),.042+.004*np.sin(u*7),12),'#5b2219','lino','testa')
    v,uv=veste([(2.06,.18,0),(1.97,.33,0),(1.85,.43,.01),(1.6,.44,.03),(1.36,.42,.06),(1.1,.47,.09),(.6,.56,.13),(.10,.62,.16)],12,seme=31,nv=140,nu=300,sz=.86);F.add('veste',v,ab,'lino','corpo',uv)
    # risvolto rosso lungo l'apertura, camicia bianca al collo
    for s in(-1,1):
        yy=np.linspace(2.0,.16,60);x=np.linspace(0,1,8);R=np.interp(yy,[.10,.6,1.1,1.36,1.6,1.85,2.0],[.79,.69,.565,.485,.475,.455,.33]);la=np.interp(yy,[.1,1.4,1.8,2.0],[.07,.075,.12,.10]);ce=np.interp(yy,[.1,1.36,1.75,2.0],[.03,.02,.07,.10]);S=np.stack([np.stack([s*(c+x*l),np.full(8,y),np.sqrt(np.maximum(.01,r*r-(c+x*l)**2))*.88+.020],-1) for y,r,l,c in zip(yy,R,la,ce)]);vv,tt=griglia(S,False);tt=tt if s<0 else tt[:,::-1];F.add('risvolto_'+('s' if s<0 else 'd'),unisci((vv,tt),(vv-V(0,0,.016),tt[:,::-1])),fo,'lino','corpo')
    F.add('camicia',mesh(lambda p:su(ell(p,(0,1.98,.20),(.13,.16,.17)),ell(p,(0,1.82,.33),(.085,.13,.075)),.05)+.006*np.sin(p[...,1]*70+4*np.sin(p[...,0]*22)),(-.2,1.62,0),(.2,2.18,.46),.0105),'#efe7d6','lino','corpo')
    F.add('cintura',tubo(np.stack([.435*np.sin(u),1.35-.03*np.cos(u),.435*.88*np.cos(u)],-1),.030,8),fo,'lino')
    for s in(-1,1):braccio(F,s,(s*.35,1.92,0),(s*.52,1.50,.08),(s*.36,1.28,.38),r=(.155,.15,.125),col=ab,mat='lino',polso=(fo,'lino'),seme=s+81,manica=1.3,presa=.2,ms=1.02,carne='#dfb08e')
    scarpe(F,'#2a1d18');return F
if __name__=='__main__':
    import pickle,time,os;D={};W=os.environ.get('VISO')
    for n,g in dict(borso=f.borso,paggio=f.paggio,guido=guido,chiozzi=chiozzi).items():
        if W and n!='chiozzi':continue
        t=time.time();F=abbassa(g(*W.split(',')) if W else g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
