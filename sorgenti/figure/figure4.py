"""Le due figure nuove del film prima della tappa 1-4: Salinguerra Torelli e Guido Monaco.
python3 figure4.py scrive figure.pkl e volti.png con borso, paggio, salinguerra, guido nella cartella corrente. Poi esporta.py.
Volti presi in prestito (di loro non esiste un ritratto dal vero): vedi LEGGIMI.md."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
def maglia_col(v,c1='#5f6672',c2='#c3cad4',p=.036):
    a=np.arctan2(v[:,0],v[:,2]);r=np.floor(v[:,1]/p);k=np.sin(a*26+r*np.pi)*.5+.5;h=np.abs(v[:,1]/p-r-.5)*2;m=np.clip(k*1.2-h*.7,0,1)[:,None];return hx(c1)*(1-m)+hx(c2)*m
def spezza(F,p,y,na,nb,mat):   # la parte alta segue la testa, quella bassa resta sulle spalle
    hi=p['v'][p['t'],1].mean(1)>y
    for n,s_,g in((na,hi,'testa'),(nb,~hi,'corpo')):
        u,i=np.unique(p['t'][s_],return_inverse=True);F.add(n,(p['v'][u],i.reshape(-1,3)),p['col'][u],mat,g)
def scarpe(F,col):
    for s in(-1,1):
        k='s' if s<0 else 'd';sc=mesh(lambda p:su(ell(p,(0,.07,.02),(.085,.075,.13)),ell(p,(0,.045,.17),(.07,.05,.13)),.05),(-.12,-.02,-.16),(.12,.18,.34),.012);F.add('scarpa_'+k,(sc[0]+V(s*.2,0,.02),sc[1]),col,'cuoio','piede_'+k);F.piv['piede_'+k]=V(s*.2,0,0)
def salinguerra():
    F=Fig();cc='#d6d1c6';O=V(0,2.47,.03)
    testa_vera(F,tuple(O),'paolo','tura-maurelio.jpg',cc,'#4d5a66',carne='#d8a582',taglio='niente',collo=.05,largo=.125,uniforme=.35,luce=.55)
    # barba bianca, piu' corta di quella del dipinto
    def bb(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.235,.105),(.200,.165,.170));d=su(d,cap(p,(0,-.29,.17),(0,-.44,.15),.125,.045),.08);d=su(d,cap(q,(.012,-.100,.300),(.105,-.160,.232),.021,.012),.02);d=ss(d,ell(p,(0,-.146,.30),(.056,.017,.07)),.015);d=np.maximum(d,y+.075);d=np.maximum(d,-(p[...,2]-.02)-.1);return d+.007*np.sin(p[...,0]*85+3*np.sin(y*16))+.003*np.sin(p[...,0]*190+y*30)
    F.add('barba',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(bb,(-.30,-.56,-.12),(.30,-.05,.38),.0095))),cc,'pelo','testa')
    for s in(-1,1):   # sopracciglia bianche
        F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.045,.080,.272),(s*.150,.078,.222),.014,.007)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.18),(max(s*.02,s*.18),.12,.31),.005))),cc,'pelo','testa')
    def cuf(p):   # cappuccio di maglia
        y=p[...,1];r=np.sqrt(p[...,0]**2+(p[...,2]+.03)**2);d=ell(p,(0,.05,-.035),(.312,.318,.322));d=np.where(y<.05,r-.314-.02*np.sin(np.clip((-y)/.3,0,1)*np.pi),d);giu=ell(p,(0,-.62,-.02),(.47,.33,.40));d=su(np.maximum(d,-.42-y),giu,.09);d=np.maximum(d,-.60-y)
        ap=np.sqrt((p[...,0]/.205)**2+((y+.045)/np.where(y>-.045,.225,.27))**2)-1;ap=np.maximum(ap*.2,-(p[...,2]-.03));d=ss(d,ap,.022);d=np.maximum(d,-ell(p,(0,.05,-.035),(.275,.28,.285)));return d+.0035*np.sin(y*175)
    v,t=mesh(cuf,(-.52,-.66,-.50),(.52,.42,.46),.0085);p=F.add('cappuccio',(v+O,t),maglia_col(v),'oro','testa');F.p.pop('cappuccio');spezza(F,p,2.13,'cuffia','mantellina','oro')
    v,uv=veste([(2.00,.30,0),(1.93,.395,.0),(1.80,.435,.01),(1.62,.43,.03),(1.42,.40,.06),(1.33,.385,.07),(1.18,.45,.12),(.75,.55,.19),(.34,.62,.24)],13,seme=11,nv=140,nu=300,sz=.84);F.add('veste',v,'#2f5574','lino','corpo',uv)
    v2,_=veste([(1.0,.40,0),(.6,.47,.05),(.17,.52,.06)],15,seme=12,nv=60,nu=300,sz=.84);F.add('usbergo',v2,maglia_col(v2[0]),'oro','corpo')
    u=np.linspace(0,2*np.pi,100);F.add('cintura',tubo(np.stack([.405*np.sin(u),np.full(100,1.34)-.05*np.sin(u+.5),.405*.87*np.cos(u)],-1),.03,8),'#4a2a18','cuoio');F.add('fibbia',tubo([(np.sin(a)*.05,1.315+np.cos(a)*.05,.372) for a in np.linspace(0,6.283,20)],.012),'#c9b070','oro')
    a=V(.45,1.36,.16);z=V(.62,.34,-.30);d=(z-a)/ln((z-a)[None])[0];w=np.linspace(0,1,14);P=a+(z-a)*w[:,None];F.add('fodero',tubo(P,np.r_[np.full(13,.036),.012],8),'#5a2f1a','cuoio');q=a-d*.05;F.add('spada',unisci(tubo([q-V(0,.03,.16),q+V(0,.03,.16)],.017,8),palla(a-d*.33,.042,10,(1,1,.6))),'#d5dae2','oro');F.add('impugnatura',tubo([q,q-d*.24],.02,8),'#3a1d14','cuoio')
    for s in(-1,1):
        braccio(F,s,(s*.37,1.93,0),(s*.56,1.52,.06),(s*.44,1.17,.27),r=(.165,.145,.095),col='#9aa1ac',mat='oro',polso=('#4a2a18','cuoio'),seme=s+61,manica=1.12,ms=1.08,carne='#d9a27e');k='s' if s<0 else 'd';m=F.p['manica_'+k];nn,nu=46,72;I=np.arange(nn*nu);j=I//nu;i=I%nu;kk=((i//2+j)%2)[:,None];m['col']=hx('#69707c')*(1-kk)+hx('#c3cad4')*kk;m['uv']=None
    scarpe(F,'#3a2016');return F
def guido(viso=('giov','schifanoia-aprile-dettaglio-960.jpg'),cp='#5f3d24',ab='#5b4a44',ca='#e6b896',sc='#3f322e',eta={}):
    """Miniatura del XII secolo (Vienna, Codex Lat. 51): giovane, senza barba, tonsura, tonaca e cocolla con cappuccio."""
    F=Fig();O=V(0,2.47,.03)
    testa_vera(F,tuple(O),*viso,cp,'#5a4632',**{**dict(carne=ca,taglio='niente',collo=.045,largo=.112,occhi_=1.16,uniforme=.85,luce=.8),**eta})
    def corona(p):   # la tonsura: solo una corona di capelli
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];st=.0045*np.sin(a*34+3*np.sin(y*9)+2*np.sin(a*7));d=ell(p,(0,.06,-.045),(.300,.318,.312));d=np.maximum(d,y-.235-.012*np.sin(a*13)-.007*np.sin(a*29));giu=-.055;d=np.where(y<.06,np.maximum(np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.02)**2)-.298,giu-y-.01*np.sin(a*9)),d)
        ap=np.maximum(np.maximum(np.abs(p[...,0])-.232,-(p[...,2]-.0)),y-.150-.010*np.sin(p[...,0]*70));d=ss(d,ap,.02);d=np.maximum(d,-ell(p,(0,.06,-.045),(.225,.24,.24)));return d+st
    F.add('capelli',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(corona,(-.42,-.20,-.42),(.42,.42,.36),.0095))),cp,'pelo','testa')
    v,uv=veste([(2.08,.17,0),(1.98,.33,0),(1.86,.42,.01),(1.6,.43,.04),(1.36,.405,.07),(1.1,.46,.10),(.6,.55,.15),(.05,.63,.19)],16,seme=21,nv=140,nu=300,sz=.86);F.add('tonaca',v,ab,'lino','corpo',uv)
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
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,salinguerra=salinguerra,guido=guido).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
