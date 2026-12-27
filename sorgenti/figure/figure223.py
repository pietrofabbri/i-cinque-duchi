"""Le figure nuove del film prima della tappa 2-23: i due copisti.
Senza nome apposta: quasi nessun copista ha firmato. Volti inventati; i vestiti vengono dalla miniatura dello scrittorio di Echternach (verso il 1040): uno in arancione con la barba, l'altro monaco in bruno.
python3 figure223.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, copista, monaco nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure23 import barba
from figure202 import antico
def copista():
    F=Fig();O=V(0,2.47,.03);ca='#e0ad86';cp='#4a4038'
    testa(F,tuple(O),ca,cp,eta=.55,grasso=.15,naso=1.4,occhi='#4a3a2a',taglio='corto',sorriso=.1);barba(F,O,cp,giu=.36,largo=.19)
    return antico(F,ca,'#d9713a','#ead9b8',seme=223,mani=(.5,.3))
def monaco():
    F=Fig();O=V(0,2.47,.03);ca='#e8bb9a';ab='#6b4032';sc='#57332a'
    testa(F,tuple(O),ca,'#6a4a2c',eta=.15,grasso=.75,naso=.7,occhi='#5a6a5a',taglio='tonsura',sorriso=.35)
    v,uv=veste([(2.08,.17,0),(1.98,.33,0),(1.86,.42,.01),(1.6,.43,.04),(1.36,.405,.07),(1.1,.46,.10),(.6,.55,.15),(.05,.63,.19)],16,seme=223,nv=140,nu=300,sz=.86);F.add('tonaca',v,ab,'lino','corpo',uv)
    # scapolare: due strisce, davanti e dietro
    for s,n in((1,'av'),(-1,'re')):
        yy=np.linspace(1.98,.24,60);x=np.linspace(-1,1,16);R=np.interp(yy,[.05,.6,1.1,1.36,1.6,1.86,1.98],[.80,.66,.53,.445,.475,.45,.33]);S=np.stack([np.stack([x*.215,np.full(16,y),s*(np.sqrt(np.maximum(.01,r*r-(x*.215)**2))*.88+.018+.012*np.sin(x*5+y*3))],-1) for y,r in zip(yy,R)]);vv,tt=griglia(S,False);tt=tt if s<0 else tt[:,::-1];F.add('scapolare_'+n,unisci((vv,tt),(vv-V(0,0,s*.014),tt[:,::-1])),sc,'lino','corpo')
    # cappuccio abbassato attorno al collo
    u=np.linspace(0,2*np.pi,90);F.add('cappuccio',unisci(*[tubo(np.stack([(.215+k*.035)*np.sin(u),2.075-k*.045-.06*np.maximum(0,np.cos(u))**2+.03*np.maximum(0,-np.cos(u)),(.205+k*.03)*np.cos(u)-.03*(np.cos(u)<0)],-1),.060+.008*np.sin(u*5+k),14) for k in(0,1)]),sc,'lino')
    F.add('punta',mesh(lambda p:su(cap(p,(0,2.02,-.26),(0,1.62,-.40),.13,.03),ell(p,(0,2.0,-.25),(.24,.12,.10)),.08),(-.34,1.5,-.55),(.34,2.2,-.05),.013),sc,'lino')
    F.add('cintura',tubo(np.stack([.42*np.sin(u),np.full(90,1.36),.42*.88*np.cos(u)],-1),.022,8),'#241a16','cuoio')
    for s in(-1,1):braccio(F,s,(s*.33,1.92,0),(s*.50,1.50,.08),(s*.33,1.30,.40),r=(.15,.15,.120),col=ab,mat='lino',polso=(ab,'lino'),seme=s+71,manica=1.45,presa=.2,ms=1.02,carne=ca)
    scarpe(F,'#2f2019');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,copista=copista,monaco=monaco).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
