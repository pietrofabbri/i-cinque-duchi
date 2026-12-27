"""La figura nuova del film prima della tappa 1-10: Guarino Veronese, maestro di greco (1374-1460).
Dalla medaglia di Matteo de' Pasti (verso il 1446) vengono i ricci corti, la fronte stempiata e il manto annodato sulla spalla. La medaglia e' di profilo e di bronzo: colore e viso di fronte sono presi in prestito da un cortigiano di Schifanoia, invecchiato.
python3 figure10.py scrive figure.pkl e volti.png con borso, paggio, guarino nella cartella corrente. Poi esporta.py."""
import sys,os;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
VISO=os.environ.get('VISO','c4,schifanoia-aprile-palio.jpg').split(',')
def guarino():
    F=Fig();O=V(0,2.47,.03);cp='#b9b2a6';ro='#7a2430';ma='#3d4f6b';ca='#dcaa88'
    testa_vera(F,tuple(O),*VISO,cp,'#4a4238',carne=ca,taglio='niente',collo=.06,largo=.122,uniforme=.6,luce=.65)
    g=np.random.default_rng(10);n=170;k=np.arange(n)+.5;fi=np.arccos(1-2*k/n);th=np.pi*(1+5**.5)*k;D=np.stack([np.sin(fi)*np.sin(th),np.cos(fi),np.sin(fi)*np.cos(th)],-1)
    # i ricci: palline schiacciate sulla calotta, solo dove la medaglia ha i capelli (tempie, sommita' arretrata, nuca)
    R=[]
    for d in D:
        c=d*V(.292,.300,.300)+V(0,.05,-.045);a=abs(np.arctan2(c[0],c[2]))
        if c[1]<-.17 or (a<1.25 and c[1]<.20) or (c[2]>.13 and c[1]<.31) or (a<1.75 and c[1]<.02):continue
        r=g.uniform(.046,.062);R.append((c,r))
    def chi(p):
        d=np.full(p.shape[:-1],9.)
        for c,r in R:d=su(d,sfera(p,c,r),.018)
        b=ell(p,(0,.05,-.045),(.292,.300,.300));b=np.maximum(b,np.maximum(-.17-p[...,1],p[...,2]*1.0-.10+np.where(p[...,1]<.12,.10,0)));d=su(d,b,.02);d=np.maximum(d,-ell(p,(0,.05,-.045),(.235,.25,.25)));return d+.006*np.sin(p[...,0]*95)*np.sin(p[...,1]*95)*np.sin(p[...,2]*95)
    F.add('capelli',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(chi,(-.42,-.28,-.45),(.42,.45,.36),.0095))),cp,'pelo','testa')
    for s in(-1,1):F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.042,.080,.270),(s*.150,.092,.220),.018,.009)+.0025*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.17),(max(s*.02,s*.18),.13,.31),.005))),'#968e82','pelo','testa')
    # veste lunga da maestro, camicia bianca al collo
    v,uv=veste([(2.08,.17,0),(1.98,.32,0),(1.86,.43,.01),(1.6,.44,.03),(1.36,.42,.06),(1.1,.47,.10),(.6,.56,.15),(.08,.63,.18)],14,seme=101,nv=140,nu=300,sz=.86);F.add('veste',v,ro,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('collo',tubo(np.stack([.195*np.sin(u),2.065+.010*np.sin(u*3),.02+.185*np.cos(u)],-1),.036,12),'#efe7d6','lino','corpo');F.add('cintura',tubo(np.stack([.435*np.sin(u),1.36-.03*np.cos(u),.435*.88*np.cos(u)],-1),.030,8),'#4a2a18','cuoio')
    # manto all'antica: passa sul petto di traverso, si annoda sulla spalla, scende dietro
    v2,uv2=veste([(2.06,.23,.0),(1.98,.37,.0),(1.86,.475,.02),(1.6,.495,.05),(1.3,.50,.08),(.9,.55,.11),(.42,.61,.14)],13,seme=102,nv=130,nu=320,sz=.90);q=v2[0];a=np.arctan2(q[:,0],q[:,2]);ok=np.where(np.abs(a)<1.62,q[:,1]>1.70+.42*np.sin(a)*1.05-.03*np.cos(a*3),q[:,1]>.42);t=v2[1][ok[v2[1]].all(1)];F.add('manto',unisci((q,t),(q*V(.972,1,.972),t[:,::-1])),ma,'lino','corpo')
    F.add('fibbia',palla((.30,2.01,.17),.055,14,(1,1,.6)),'#d9a94e','oro','corpo')
    for s in(-1,1):braccio(F,s,(s*.35,1.92,0),(s*.53,1.50,.08),(s*.37,1.28,.38),r=(.155,.15,.13),col=ro,mat='velluto',polso=('#efe7d6','lino'),seme=s+121,manica=1.3,presa=.2,ms=1.03,carne=ca)
    scarpe(F,'#2a1d18');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,guarino=guarino).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
