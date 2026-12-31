"""Personaggi modellati con campi di distanza (superfici morbide) e panneggi. y in alto, z in avanti, piedi a y=0."""
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
def hx(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])
V=lambda *a:np.array(a,float)
ln=lambda v:np.sqrt((v**2).sum(-1))
def ell(p,c,r):q=(p-V(*c))/V(*r);k0=ln(q);k1=ln(q/V(*r));return k0*(k0-1)/np.maximum(k1,1e-6)
def sfera(p,c,r):return ln(p-V(*c))-r
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=V(*a);b=V(*b);ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return ln(p-a-t[...,None]*ab)-(ra+(rb-ra)*t)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def ss(a,b,k):return -su(-a,b,k)       # a meno b
def si(a,b,k):return -su(-a,-b,k)
def mesh(f,lo,hi,h,lisc=0):
    lo=V(*lo);hi=V(*hi);n=np.ceil((hi-lo)/h).astype(int)+1;ax=[lo[i]+np.arange(n[i])*h for i in range(3)]
    G=np.empty(n,np.float32)
    for i in range(0,n[0],24):
        P=np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1);G[i:i+24]=f(P)
    if lisc:G=gaussian_filter(G,lisc)
    v,t,_,_=marching_cubes(G,0,spacing=(h,)*3);return v+lo,t[:,::-1]
def normali(v,t):
    n=np.zeros_like(v);a=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);[np.add.at(n,t[:,i],a) for i in range(3)];return n/np.maximum(ln(n),1e-9)[:,None]
def griglia(P,chiudi=True):  # P[nv,nu,3] superficie; chiudi: giro completo in u
    a,b,_=P.shape;I=np.arange(a*b).reshape(a,b);J=np.roll(I,-1,1) if chiudi else I[:,1:];I2=I if chiudi else I[:,:-1]
    q=[I2[:-1],J[:-1],J[1:],I2[1:]];t=np.concatenate([np.stack([q[0],q[1],q[2]],-1).reshape(-1,3),np.stack([q[0],q[2],q[3]],-1).reshape(-1,3)]);return P.reshape(-1,3).copy(),t
class Fig:
    """parti: nome -> dict(v,t,col,uv,mat,g). g = gruppo che si muove insieme"""
    def __init__(s):s.p={};s.piv={}
    def add(s,nome,vt,col,mat='panno',g='corpo',uv=None):
        v,t=vt;c=np.broadcast_to(hx(col) if isinstance(col,str) else np.asarray(col,float),(len(v),3)).copy();s.p[nome]=dict(v=v.astype(float),t=t,col=c,mat=mat,g=g,uv=uv);return s.p[nome]
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
gau=lambda v,c,r:np.exp(-(((v-V(*c))/V(*(r if hasattr(r,'__len__') else (r,)*3)))**2).sum(-1))
# ---- testa ----  origine al centro del cranio
def testa(F,o,carne='#e2ae8b',capelli='#3a241a',eta=.7,grasso=.6,naso=1,occhi='#5a3a22',giov=0,ciglia=None,barba=None,h=.0072,occ=1.0,taglio='caschetto',sorriso=.25):
    o=V(*o);G=grasso;Lj=-.115+.02*giov;oy=.02;ox=.097;oz=.212;ro=.056*occ
    def viso(p,anche=True):
        a=np.abs(p[...,0]);q=np.stack([a,p[...,1],p[...,2]],-1)
        d=ell(p,(0,.075,-.03),(.262,.285,.292));d=su(d,ell(p,(0,Lj,.055),(.182+.026*G,.205-.02*giov,.205)),.09)
        d=su(d,sfera(q,(.115,-.072,.142),.092+.018*G),.075);d=su(d,sfera(p,(0,-.262+.03*giov,.172),.056),.075)
        if G>.2:d=su(d,ell(p,(0,-.292,.075),(.15,.07*G+.02,.135)),.06)
        d=su(d,cap(q,(.03,.092,.243),(.15,.084,.185),.026-.008*giov),.05)
        d=ss(d,sfera(q,(ox,oy,.283),.058),.062)
        nl=naso;d=su(d,cap(p,(0,.07,.246),(0,-.045,.300+.022*nl),.021,.031+.004*nl),.042);d=su(d,sfera(p,(0,-.057,.312+.02*nl),.034+.004*nl),.022);d=su(d,sfera(q,(.034,-.068,.282+.01*nl),.0215),.018)
        if naso>1:d=su(d,sfera(p,(0,.028,.282),.024),.03)
        d=ss(d,sfera(q,(.017,-.088,.309+.012*nl),.0085),.012)
        # bocca: arco muscolare, labbra, taglio
        yb=-.153+sorriso*.05*(q[...,0]/.075)**2;z0=.262
        d=su(d,ell(p,(0,-.15,.205),(.095,.062,.062)),.05)
        lu=np.sqrt((p[...,1]-yb-.0125)**2+(p[...,2]-z0-.004+q[...,0]**2*2.6)**2)-.0145*np.clip(1-(q[...,0]/.078)**2,0,1)**.5
        li=np.sqrt((p[...,1]-yb+.0150)**2+(p[...,2]-z0+.001+q[...,0]**2*2.6)**2)-.0175*np.clip(1-(q[...,0]/.066)**2,0,1)**.5
        d=su(d,np.maximum(lu,q[...,0]-.08),.012);d=su(d,np.maximum(li,q[...,0]-.07),.012)
        tg=np.sqrt((p[...,1]-yb)**2+(np.maximum(0,z0+.004-q[...,0]**2*2.6-p[...,2]))**2*.0+0)-.0042;tg=np.maximum(tg,q[...,0]-.079);tg=np.maximum(tg,.235-q[...,0]**2*2.6-p[...,2]);d=ss(d,tg,.006)
        # pieghe dell'età
        if eta>.3:d=ss(d,cap(q,(.052,-.075,.268),(.098,-.158,.222),.004),.022*eta)
        d=su(d,cap(p,(0,-.2,-.02),(0,-.47,-.055),.128+.02*G),.06)
        e=ell(q,(.268,-.005,-.01),(.028,.068,.045));e=ss(e,ell(q,(.292,.0,.006),(.014,.042,.026)),.012);d=su(d,e,.02);return d
    v,t=mesh(viso,(-.36,-.47,-.36),(.36,.40,.40),h);c=np.tile(hx(carne),(len(v),1));q=np.abs(v)*V(1,0,0)+v*V(0,1,1)
    def tinge(c,m,col,k):m=np.clip(m*k,0,1)[:,None];return c*(1-m)+hx(col)*m
    c=tinge(c,gau(q,(.135,-.075,.2),(.075,.06,.09)),'#d9705c',.42);c=tinge(c,gau(v,(0,-.06,.33),(.045,.04,.05)),'#d9705c',.35);c=tinge(c,gau(q,(ox,oy,.25),(.062,.045,.06)),'#a86a55',.38)
    if eta>.4 and not barba:c=tinge(c,gau(q,(.09,-.2,.2),(.13,.09,.14)),'#a98878',.34)
    yb=-.153+sorriso*.05*(q[:,0]/.075)**2;lab=np.clip(1-((v[:,1]-yb)/np.where(v[:,1]>yb,.0265,.033)/np.clip(1-(q[:,0]/.082)**2,.02,1)**.5)**2,0,1)*(v[:,2]>.2)*(q[:,0]<.080);c=tinge(c,sm(0,.45,lab),'#a9483f' if not giov else '#c2594d',.85);c=tinge(c,(np.abs(v[:,1]-yb)<.0055)*(q[:,0]<.078)*(v[:,2]>.2)*1.,'#4a1a18',.8)
    F.add('viso',(v+o,t),c,'pelle','testa')
    for s,n in((-1,'s'),(1,'d')):
        c0=o+V(s*ox,oy,oz);th=np.linspace(0,np.pi,49);ph=np.linspace(0,2*np.pi,64,endpoint=False);T,Ph=np.meshgrid(th,ph,indexing='ij');P=np.stack([np.sin(T)*np.cos(Ph),np.sin(T)*np.sin(Ph),np.cos(T)],-1);vv,tt=griglia(P);an=np.arccos(np.clip(vv[:,2],-1,1));an2=an
        cc=np.tile(hx('#f2ece2'),(len(vv),1));ir=.50;cc[an2<ir]=hx(occhi);m=(an2<ir)&(an2>.36);cc[m]=hx(occhi)*.45;m=(an2<.36)&(vv[:,1]<-.05);cc[m]=np.minimum(1,hx(occhi)*1.55+.05);cc[an2<.22]=.012
        F.add('occhio_'+n,(vv*ro+c0,tt),cc,'occhio','occhio_'+n);F.piv['occhio_'+n]=c0
        for alto in(1,0):  # palpebre: spicchi di sfera che ruotano
            a=np.linspace(-1.5,1.5,33);b=np.linspace(0,1.15,15) if alto else np.linspace(0,.9,12);A,B=np.meshgrid(a,b,indexing='xy')
            y0=(.42-.12*eta if alto else -.50)*np.cos(A*.98);el=y0+(B if alto else -B);R=ro*(1.10+.05*np.exp(-(B/.10)**2));P=np.stack([np.sin(A)*np.cos(el),np.sin(el),np.cos(A)*np.cos(el)],-1)*R[...,None]
            vv,tt=griglia(P,False);
            if not alto:tt=tt[:,::-1]
            cc=np.tile(hx(carne)*V(.86,.74,.70),(len(vv),1));bb=B.reshape(-1);cc[bb<.05]=hx('#3a201a') if alto else hx(carne)*.7
            F.add(('palp_' if alto else 'palpg_')+n,(vv+c0,tt),cc,'pelle',('palp_' if alto else 'testa_')+n if alto else 'testa');F.piv['palp_'+n]=c0
        cg=ciglia or capelli
        def sop(p):
            d=1e9
            K=[(.035,.092,.268),(.075,.112,.262),(.125,.108,.236),(.165,.084,.196)];R_=[.0135,.0155,.0125,.006]
            for i in range(3):d=np.minimum(d,cap(p,(s*K[i][0],K[i][1]-.004*0,K[i][2]),(s*K[i+1][0],K[i+1][1],K[i+1][2]),R_[i],R_[i+1]))
            return d+.0022*np.sin(p[...,0]*330+p[...,1]*300)
        F.add('ciglio_'+n,tuple(np.add(x,o) if i==0 else x for i,x in enumerate(mesh(sop,(min(s*.02,s*.19),.06,.17),(max(s*.02,s*.19),.14,.29),.005))),cg,'pelo','ciglio_'+n);F.piv['ciglio_'+n]=o
    def chioma(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];st=.0075*np.sin(a*46+3*np.sin(y*9)+2*np.sin(a*7))+.004*np.sin(a*97+y*14)
        giu={'caschetto':-.215,'corto':-.07,'tonsura':-.05}[taglio];d=ell(p,(0,.06,-.045),(.318,.32,.325));d=np.where(y<.06,np.sqrt((p[...,0]/1.0)**2+((p[...,2]+.045)/1.02)**2)-.316-.03*sm(.0,giu,y),d);d=np.maximum(d,giu-y-.012*np.sin(a*9))
        d=su(d,np.sqrt((np.sqrt(p[...,0]**2+(p[...,2]+.045)**2)-.322)**2+(y-giu-.03)**2)-.034,.03) if taglio=='caschetto' else d
        # apertura per il viso
        ap=np.maximum(np.abs(p[...,0])-(.198+.02*np.sin(y*12)),-(p[...,2]-.02));ap=np.maximum(ap,y-(.17-.05*(p[...,0]/.2)**2));d=ss(d,ap,.025);d=-su(-d,-(p[...,2]-.115-.10*sm(.0,.16,y)),.03);d=np.maximum(d,-(ell(p,(0,.06,-.045),(.25,.26,.262))));
        if taglio=='tonsura':d=np.maximum(d,y-.10)
        return d+st
    F.add('capelli',tuple(np.add(x,o) if i==0 else x for i,x in enumerate(mesh(chioma,(-.42,-.30,-.42),(.42,.42,.34),.0095))),capelli,'pelo','testa')
    if barba:
        def bb(p):
            a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.235,.11),(.205,.17,.17));d=su(d,cap(p,(0,-.3,.17),(0,-.56,.15),.13,.035),.08);d=su(d,cap(q,(.012,-.112,.285),(.10,-.165,.235),.02,.013),.02);d=ss(d,ell(p,(0,-.153,.29),(.055,.018,.06)),.015);d=np.maximum(d,y+.085);d=np.maximum(d,-(p[...,2]-.02)-.1);return d+.007*np.sin(p[...,0]*85+3*np.sin(y*16))+.003*np.sin(p[...,0]*190+y*30)
        F.add('barba',tuple(np.add(x,o) if i==0 else x for i,x in enumerate(mesh(bb,(-.30,-.64,-.12),(.30,-.06,.36),.0095))),barba,'pelo','testa')
    F.piv['testa']=o+V(0,-.28,-.04)
def tessera_occhio(col,n=512):
    y,x=(np.mgrid[0:n,0:n]+.5)/n*2-1;r=np.hypot(x,y);a=np.arctan2(y,x);k=sm;co=hx(col);C=np.ones((n,n,3))*hx('#efe6d8');C*=(1-.18*k(.35,1.,r))[...,None];ir=.44
    raggi=.85+.18*np.sin(a*37+3*np.sin(a*5))*k(.18,.3,r)+.25*k(.1,-.4,y);I=co*raggi[...,None];I=I*(1-.65*k(ir*.80,ir,r))[...,None];w=k(ir+.02,ir-.02,r)[...,None];C=C*(1-w)+I*w;w=k(.225,.195,r)[...,None];C=C*(1-w)+.02*w
    w=k(.085,.055,np.hypot(x+.13,y-.15))[...,None];return np.clip(C*(1-w)+w,0,1)
# ---- testa con un volto vero ----  la forma e i colori vengono da un ritratto (vedi volto.py)
import sys as _s
TESSERE=[]          # tessere 512x512 dei volti, una accanto all'altra
def testa_vera(F,o,nome,foto,capelli,occhi,carne=None,taglio='caschetto',collo=.06,largo=.128,capo=None,h=.0095,vivo=0,labbra=None,**k):   # vivo: per le fotografie in bianco e nero, porta il colore della carne su tutto il viso
    from volto import leggi,uv_di,OVALE,AS,QUI,RIT;from scipy.interpolate import LinearNDInterpolator as LI,NearestNDInterpolator as NI
    o=V(*o);d=leggi(QUI+nome+'.npz',RIT+foto,**{('occhi' if a=='occhi_' else a):b for a,b in k.items()});C=d['C'];pl=d['pelle']
    if carne is not None:g=(hx(carne)/pl)**.8;C=np.clip(C*g,0,1);pl=np.clip(pl*g,0,1)
    if vivo and carne is not None:
        from skimage.color import rgb2lab,lab2rgb;lb=rgb2lab(C);tn=rgb2lab(hx(carne)[None,None])[0,0];ab=tn[1:]*np.clip(lb[...,:1]/tn[0],.35,1.05);lb[...,1:]=lb[...,1:]*(1-vivo)+ab*vivo
        if labbra:yy,xx=np.mgrid[0:C.shape[0],0:C.shape[1]]/C.shape[0];lb[...,1]+=9*np.exp(-((xx-.5)/.088)**4-((yy-1+labbra)/.030)**4)   # un po' di rosa sulle labbra
        C=np.clip(lab2rgb(lb),0,1);pl=np.median(C[:40].reshape(-1,3),0)
    it=len(TESSERE);TESSERE.extend([C,tessera_occhio(occhi)]);tess=lambda p:np.stack([(np.clip(uv_di(p)[:,0],.004,.996)+it),np.clip(uv_di(p)[:,1],.004,.996)],-1)
    v,t=d['v'],d['t'];th=lambda p:np.arctan2(p[:,0]-AS[0],p[:,2]-AS[1]);ra=lambda p:np.hypot(p[:,0]-AS[0],p[:,2]-AS[1])
    e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);E,c=np.unique(e,axis=0,return_counts=True);bo=np.unique(E[c==1]);cd=[x[0] for x in d['occhi']];lo=np.min([ln((v[bo]-c_)[:,:2]) for c_ in cd],0);ov=bo[lo>.085];BO=v[ov]   # contorno del viso
    # testa di base: cranio, mascella, collo, orecchie. Il viso la copre; attorno al contorno si raccorda
    yb=v[:,1].min();Lj=(yb+.19)
    def base(p):
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);r=ell(p,(0,.075,-.035),(.258,.285,.285));r=su(r,ell(p,(0,yb+.185,.03),(.205,.175,.20)),.08);r=su(r,cap(p,(0,-.17,-.03),(0,-.50,-.06),largo,largo+.012),.07);x=ell(q,(.262,-.015,-.015),(.022,.058,.040));x=ss(x,ell(q,(.283,-.01,.0),(.012,.036,.022)),.01);return su(r,x,.018)
    b,bt=mesh(base,(-.36,-.50,-.36),(.36,.40,.36),h)
    A=np.stack([th(v)*.24,v[:,1]],-1);B=np.stack([th(b)*.24,b[:,1]],-1);Ro=np.stack([th(BO)*.24,BO[:,1]],-1);rt=LI(A,ra(v))(B);dentro=np.isfinite(rt)&(np.abs(th(b))<1.75)
    from scipy.spatial import cKDTree;D3,j=cKDTree(BO).query(b,k=6);w=1/(D3+.004);w/=w.sum(1)[:,None];rB=(ra(BO)[j]*w).sum(1);dd=D3[:,0];sotto=np.clip((yb-b[:,1])/.03,0,1);fal=np.where(b[:,1]<yb,collo,.11);f=np.exp(-(dd/fal)**2);dr=np.clip(rB-ra(b),-.08,.08)*f
    dq=np.min([ln((b-V(c_[0],c_[1],b[0,2]*0))[:,:2]) for c_ in cd],0);incavo=.012+.075*np.exp(-(dq/.055)**4);r=ra(b);nr=np.where(dentro,np.where(np.isfinite(rt),rt,0)-incavo,r+dr);k_=nr/np.maximum(r,1e-6);b[:,0]=AS[0]+(b[:,0]-AS[0])*k_;b[:,2]=AS[1]+(b[:,2]-AS[1])*k_
    F.add('cranio',(b+o,bt),pl,'volto','testa',tess(b))
    # il viso, col bordo appena infilato nella testa e le palpebre con un po' di spessore
    vv=v.copy();q=1-.010/ra(v[ov]);vv[ov,0]=AS[0]+(v[ov,0]-AS[0])*q;vv[ov,2]=AS[1]+(v[ov,2]-AS[1])*q
    nb=len(vv);ex=[];et=[];uvv=tess(v);eu=[]
    for (c_,r_,la,al) in d['occhi']:
        an=np.array([x for x in bo if ln((v[x]-c_)[None,:2])[0]<.085]);s_=set(an);m=dict(zip(an,range(nb+sum(map(len,ex)),10**9)));P=v[an]+(c_-v[an])*.33;ex.append(P);eu.append(uvv[an]);
        for a_,b_ in E[c==1]:
            if a_ in s_ and b_ in s_:et+=[[a_,b_,m[b_]],[a_,m[b_],m[a_]]]
    F.add('volto',(np.vstack([vv]+ex)+o,np.vstack([t,np.array(et)])),pl,'volto','testa',np.vstack([uvv]+eu));n=normali(vv,t);
    if n[np.argmax(vv[:,2]),2]<0:F.p['volto']['t']=F.p['volto']['t'][:,::-1]
    for (c0,ro,la,al),n in zip(d['occhi'],'sd'):
        c0=c0+o;T,Ph=np.meshgrid(np.r_[np.linspace(0,.8,26),np.linspace(.86,np.pi,14)],np.linspace(0,2*np.pi,48,endpoint=False),indexing='ij');P,tt=griglia(np.stack([np.sin(T)*np.cos(Ph),np.sin(T)*np.sin(Ph),np.cos(T)],-1));an=np.arccos(np.clip(P[:,2],-1,1));q=np.minimum(an/.95,1)[:,None]*P[:,:2]/np.maximum(ln(P[:,:2]),1e-6)[:,None];uo=np.stack([np.clip(q[:,0]*.5+.5,.01,.99)+it+1,np.clip(q[:,1]*.5+.5,.01,.99)],-1)
        F.add('occhio_'+n,(P*ro+c0,tt),'#ffffff','volto','occhio_'+n,uo);F.piv['occhio_'+n]=c0
        A_,Bb=np.meshgrid(np.linspace(-1.25,1.25,25),np.linspace(0,1.25,13));el=.62+Bb;R=ro*1.05;P=np.stack([np.sin(A_)*np.cos(el*np.cos(A_*.5)**.0),np.sin(el),np.cos(A_)*np.cos(el)],-1)*R;vp,tp=griglia(P,False);cc=np.tile(pl*V(.93,.86,.84),(len(vp),1));cc[Bb.ravel()<.06]=hx('#4a2a1e');F.add('palp_'+n,(vp+c0,tp),cc,'pelle','palp_'+n);F.piv['palp_'+n]=c0
        F.add('ciglio_'+n,palla(c0-V(0,0,.05),.004,4),capelli,'pelo','ciglio_'+n);F.piv['ciglio_'+n]=o
    if taglio!='niente':
        def chioma(p):
            a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];on=.022*np.sin(y*26+a*3)*sm(.05,-.12,y) if taglio=='onde' else 0;st=.0045*np.sin(a*30+3*np.sin(y*9)+2*np.sin(a*7))
            giu={'caschetto':-.20,'onde':-.235,'corto':-.05}[taglio];R=.300;d=ell(p,(0,.06,-.045),(R,.315,.312));d=np.where(y<.06,np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.02)**2)-(R-.004)-.030*sm(.0,giu,y)-on,d);d=np.maximum(d,giu-y-.012*np.sin(a*9))
            if taglio in('onde','caschetto'):d=su(d,np.sqrt((np.sqrt(p[...,0]**2+(p[...,2]+.045)**2)-R)**2+(y-giu-.03)**2)-(.046 if taglio=='onde' else .030),.03)
            lat={'caschetto':.212,'onde':.222,'corto':.232}[taglio];ap=np.maximum(np.abs(p[...,0])-(lat+.012*np.sin(y*12)),-(p[...,2]-.0));ap=np.maximum(ap,y-(.165-.05*(p[...,0]/.2)**2));d=ss(d,ap,.02);d=-su(-d,-(p[...,2]-.085-.12*sm(.0,.16,y)),.03);d=np.maximum(d,-ell(p,(0,.06,-.045),(.225,.24,.24)));return d+st
        F.add('capelli',tuple(np.add(x,o) if i==0 else x for i,x in enumerate(mesh(chioma,(-.42,-.32,-.42),(.42,.42,.34),.0095))),capelli,'pelo','testa')
    F.piv['testa']=o+V(0,-.28,-.04);F.carne='#%02x%02x%02x'%tuple(int(255*x) for x in pl);return F
# ---- mani ----  palmo verso il basso, dita verso -y; presa: dita chiuse attorno a un'asta lungo z
def mano(lato,presa=0.,carne='#e2ae8b',s=1.,h=.0062):
    L=lato
    def f(p):
        p=p/s;d=ell(p,(0,-.075,0),(.036,.082,.066));d=su(d,cap(p,(0,0,0),(0,-.05,0),.043,.045),.03)
        for i,(z,l) in enumerate([(.047,.088),(.017,.10),(-.014,.095),(-.043,.075)]):
            a=V(0,-.135+.008*abs(i-1.3),z);c=.22+presa*1.35;q=a;ang=0
            for j,(ll,r) in enumerate([(l*.5,.0172),(l*.34,.0152),(l*.27,.0132)]):
                ang+=c*(1 if j else .75);b=q+ll*V(-L*np.sin(ang),-np.cos(ang),0);d=su(d,cap(p,q,b,r,r-.0015),.009);q=b
        a=V(-L*.01,-.045,.052);b=a+V(-L*(.03+.03*presa),-.045,.035-.01*presa);c=b+V(-L*(.012+.045*presa),-.05,.004-.022*presa);d=su(d,cap(p,a,b,.021,.0175),.02);return su(d,cap(p,b,c,.0175,.0135),.008)*s
    v,t=mesh(f,(-.17*s,-.27*s,-.10*s),(.17*s,.06*s,.13*s),h*s);c=np.tile(hx(carne),(len(v),1));k=sm(-.13*s,-.25*s,v[:,1])[:,None]*.25;return v,t,c*(1-k)+hx('#d9705c')*k
# ---- panneggi ----
def veste(prof,n_pieghe=22,prof_p=.10,nu=260,nv=120,y_nod=None,sx=1.,sz=.82,seme=0,asim=.012,spalla=None):
    """prof: [(y,raggio,ampiezza pieghe)] dall'alto in basso; pieghe a canna d'organo che si aprono verso il fondo"""
    Pp=np.array(prof,float);y=np.interp(np.linspace(0,1,nv)**1.0,np.linspace(0,1,len(Pp)),Pp[:,0]);yy=np.linspace(Pp[0,0],Pp[-1,0],nv);from scipy.interpolate import PchipInterpolator as I
    o=np.argsort(Pp[:,0]);R=I(Pp[o,0],Pp[o,1])(yy);A=I(Pp[o,0],Pp[o,2])(yy);u=np.linspace(0,2*np.pi,nu,endpoint=False);Y,U=np.meshgrid(yy,u,indexing='ij');R=R[:,None];A=A[:,None];rg=np.random.default_rng(abs(int(seme))+7);w=sum(a*np.sin(k*u+f) for k,a,f in zip((1,2,3,5),rng_(rg,.5),rg.uniform(0,6,4)))
    fu=n_pieghe*u+1.2*w;on=.5+.5*np.cos(fu);on=on**.72;alt=.75+.25*np.sin(3*u+rg.uniform(0,6))+.15*np.sin(7*u+1)
    r=R*(1+A*(on-.55)*alt)+asim*np.sin(2*u+Y*2.1)*sm(Pp[0,0]-.3,Pp[-1,0],Y);X=r*np.sin(U)*sx;Z=r*np.cos(U)*sz;v,t=griglia(np.stack([X,Y,Z],-1));uv=np.stack([(U/(2*np.pi)),Y],-1).reshape(-1,2);occ=(on*alt)
    return (v,t[:,::-1]),uv
def rng_(g,a):return g.uniform(-a,a,4)
def tornio(prof,nu=72,sx=1,sz=1,fo=None):
    P=np.array(prof,float);u=np.linspace(0,2*np.pi,nu,endpoint=False);r=P[:,1][:,None]*(1+(fo(u)[None] if fo else 0));Y=np.repeat(P[:,0][:,None],nu,1);v,t=griglia(np.stack([r*np.sin(u)*sx,Y,r*np.cos(u)*sz],-1));return v,t[:,::-1]
def tubo(P,r,n=10,chiuso=False):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=ln(T)[:,None];r=np.broadcast_to(r,len(P));a=np.cross(T,V(.31,.9,.2));a/=ln(a)[:,None];b=np.cross(T,a);u=np.linspace(0,2*np.pi,n,endpoint=False);Q=P[:,None]+r[:,None,None]*(a[:,None]*np.cos(u)[None,:,None]+b[:,None]*np.sin(u)[None,:,None]);v,t=griglia(Q);m=len(v);v=np.vstack([v,P[0],P[-1]]);k=np.arange(n);t=np.vstack([t,np.stack([np.full(n,m),(k+1)%n,k],-1),np.stack([np.full(n,m+1),m-n+k,m-n+(k+1)%n],-1)]);return v,t
def palla(c,r,n=16,sc=(1,1,1)):
    th=np.linspace(0,np.pi,n);ph=np.linspace(0,2*np.pi,n*2,endpoint=False);T,P=np.meshgrid(th,ph,indexing='ij');v,t=griglia(np.stack([np.sin(T)*np.cos(P),np.cos(T),np.sin(T)*np.sin(P)],-1));return v*r*V(*sc)+V(*c),t[:,::-1]
def unisci(*L):
    v=[];t=[];n=0
    for a,b in L:v.append(a);t.append(b+n);n+=len(a)
    return np.vstack(v),np.vstack(t)
def pelliccia(P,r,seme=0): # bordo di pelliccia: tubo irregolare e fitto
    P=np.asarray(P,float);s=np.r_[0,np.cumsum(ln(np.diff(P,axis=0)))];m=int(s[-1]/.014)+2;q=np.linspace(0,s[-1],m);P=np.stack([np.interp(q,s,P[:,i]) for i in range(3)],-1);v,t=tubo(P,r,26);n=normali(v,t);rg=np.random.default_rng(abs(int(seme))+7);return v+n*(rg.uniform(-.13,.22,len(v))*r)[:,None],t
def braccio(F,s,sp,go,po,r=(.17,.155,.125),col='#b3202f',mat='broccato',manica=1.5,polso=None,presa=0.,carne='#e2ae8b',ms=1.,seme=0,fodera=None):
    """spalla, gomito, polso: manica ampia che si stringe al polso; il gomito è morbido. Tutto nel gruppo braccio_s/d"""
    sp,go,po=[V(*x) for x in(sp,go,po)];n=n_=46;t=np.linspace(0,1,n);a=sp+(go-sp)*1;B=((1-t)**2)[:,None]*sp+(2*t*(1-t))[:,None]*(go*1.0+(go-(sp+po)/2)*.55)+(t**2)[:,None]*po
    T=np.gradient(B,axis=0);T/=ln(T)[:,None];rr=np.interp(t,[0,.03,.07,.13,.45,.78,.95,1],[.004,r[0]*.62,r[0]*.88,r[0],r[1]*manica,r[1]*manica*.92,r[2],r[2]*.92]);ref=V(0,0,1) if abs(T[0][2])<.8 else V(1,0,0);a=np.cross(T,ref);a/=ln(a)[:,None];b=np.cross(T,a);nu=72;u=np.linspace(0,2*np.pi,nu,endpoint=False);rg=np.random.default_rng(abs(int(seme*3+3)))
    pg=1+(.055*np.sin(9*u[None]+6*t[:,None]+rg.uniform(0,6))+.035*np.sin(5*u[None]-14*t[:,None]))*np.sin(np.pi*np.clip(t*1.05,0,1))[:,None]+.05*np.sin(t[:,None]*46+2*np.sin(u[None]+1))*sm(.70,.9,t)[:,None]*(1-sm(.94,1,t))[:,None]
    Q=B[:,None]+(rr[:,None]*pg)[...,None]*(a[:,None]*np.cos(u)[None,:,None]+b[:,None]*np.sin(u)[None,:,None]);v,tt=griglia(Q);k='s' if s<0 else 'd';uv=np.stack([np.repeat(u[None]/(2*np.pi)*.45,n,0),np.repeat((t*ln((po-sp)[None])[0]*1.4)[:,None],nu,1)],-1).reshape(-1,2);tt=orienta(v,tt,B);F.add('manica_'+k,(v,tt),col,mat,'braccio_'+k,uv);F.piv['braccio_'+k]=sp
    if polso:
        w=np.linspace(0,2*np.pi,40);C=po-T[-1]*.02+(a[-1][None]*np.cos(w)[:,None]+b[-1][None]*np.sin(w)[:,None])*(r[2]*.95);F.add('polso_'+k,pelliccia(C,.042,seme) if polso[1]=='pelo' else tubo(C,.028,10),polso[0],polso[1],'braccio_'+k)
    mv,mt,mc=mano(s,presa,carne,ms);d=T[-1];y=-d;x=np.cross(y,V(0,0,1));x=V(1,0,0) if ln(x[None])[0]<.2 else x/ln(x[None])[0];z=np.cross(x,y);M=np.stack([x,y,z],-1);F.add('mano_'+k,((mv@M.T)+po-d*.012,mt),mc,'pelle','braccio_'+k);return M,po
def orienta(v,t,asse):
    n=normali(v,t);from scipy.spatial import cKDTree;i=cKDTree(asse).query(v)[1];return t[:,::-1] if ((v-asse[i])*n).sum()<0 else t
# ---- personaggi ----
def borso():
    F=Fig();ro='#a81f2b';testa_vera(F,(0,2.47,.03),'borso','schifanoia-aprile-dettaglio.jpg','#8d8578','#5a4632',carne='#e3b08c',taglio='onde',collo=.10,largo=.150)
    # veste rossa damascata, pieghe a canna d'organo, bordi di pelliccia, cintura
    v,uv=veste([(2.14,.17,.0),(2.06,.33,.0),(1.94,.47,.01),(1.70,.515,.05),(1.46,.50,.07),(1.33,.475,.09),(1.18,.53,.12),(.8,.62,.17),(.4,.70,.21),(.06,.76,.24)],19,seme=2,sz=.86,nv=170,nu=380);F.add('veste',v,ro,'broccato','corpo',uv)
    def bordo(y,r0,rr,sz=.86,seme=0,g='corpo',n='orlo',col='#d9c7a8'):u=np.linspace(0,2*np.pi,120);F.add(n,pelliccia(np.stack([r0*np.sin(u),np.full(120,y),r0*sz*np.cos(u)],-1),rr,seme),col,'pelo',g)
    u=np.linspace(0,2*np.pi,380,endpoint=False);V0=v[0].reshape(170,380,3)[-3];F.add('orlo',pelliccia(np.vstack([V0,V0[:1]]),.05,1),'#d9c7a8','pelo','corpo');bordo(2.085,.245,.062,.9,2,n='collo')
    F.add('fodera',pelliccia([(0,1.70,.448),(0,1.62,.45),(0,1.55,.445),(0,1.36,.425)],.034,4),'#d9c7a8','pelo','corpo')
    C=np.stack([.487*np.sin(u),np.full(380,1.33)+.012*np.cos(u),.487*.88*np.cos(u)],-1);w=[tubo(np.vstack([C+V(0,d,0),C[:1]+V(0,d,0)]),.02,8) for d in(-.024,.0,.024)];F.add('cintura',unisci(*w),'#5a2f1a','cuoio');F.add('fibbia',unisci(tubo([(np.sin(a)*.055,1.33+np.cos(a)*.055,.462) for a in np.linspace(0,6.283,24)],.013),palla((0,1.33,.46),.02)),'#d9a441','oro')
    a=np.linspace(-1.32,1.32,34);col=[palla((np.sin(x)*.30,2.00-.20*np.cos(x)**1.0,.10+.30*np.cos(x)),.024,10) for x in a];F.add('perle',unisci(*col),'#f3ede0','perla')
    F.add('fermaglio',unisci(palla((0,1.755,.455),.052,10,(1,1,.5)),*[palla((np.cos(q)*.062,1.755+np.sin(q)*.062,.452),.017,8) for q in np.linspace(0,5.5,8)]),'#d9a441','oro');F.add('diamante',palla((0,1.755,.478),.03,6,(1,1,.7)),'#cfe6f5','gemma')
    # berretta rossa alta, morbida
    f=lambda q:.012*np.sin(3*q+1);b=tornio([(-.03,.262),(-.03,.300),(-.02,.318),(.06,.322),(.16,.328),(.225,.334),(.236,.330),(.236,.306),(.225,.300),(.30,.306),(.42,.318),(.52,.324),(.575,.308),(.600,.26),(.606,.15),(.600,.001)],120,1,1.04);bv=b[0].copy();y=bv[:,1].copy();q=np.arctan2(bv[:,0],bv[:,2]);can=(np.cos(q*9)*.5+.5)**6;k=1-.045*can*sm(.24,.30,y)*sm(.56,.50,y);bv[:,0]*=k;bv[:,2]*=k;ind=sm(-.32,.32,-bv[:,2]);bv[:,1]=y*(1-.10*(1-ind))-.055*(ind-.5)*sm(.30,.0,y);bv[:,2]-=.10*y;F.add('berretta',(bv+V(0,2.665,.0),b[1]),'#c4261f','velluto','testa')
    for s in(-1,1):braccio(F,s,(s*.38,1.955,0),(s*.60,1.52,.02),(s*.50,1.16,.24),col=ro,polso=('#d9c7a8','pelo'),seme=s,manica=1.45,ms=1.12)
    for s in(-1,1):F.add('scarpa_'+'sxd'[s+1],mesh(lambda p:su(ell(p,(0,.07,.02),(.085,.075,.13)),ell(p,(0,.045,.17),(.07,.05,.13)),.05),(-.12,-.02,-.16),(.12,.18,.34),.012),'#3a1712','cuoio','piede_'+('s' if s<0 else 'd'));q=F.p['scarpa_'+'sxd'[s+1]];q['v']+=V(s*.2,0,.02);F.piv['piede_'+('s' if s<0 else 'd')]=V(s*.2,0,0)
    return F
def papa():
    F=Fig();testa_vera(F,(0,2.47,.03),'papa','paolo-ii.jpg','#6b5a48','#3d2c1e',carne='#e6b596',taglio='corto',collo=.10,largo=.150,uniforme=.6,occhi_=.96)
    v,uv=veste([(2.10,.18,0),(1.98,.40,0),(1.7,.47,.03),(1.2,.50,.08),(.6,.56,.13),(.05,.63,.17)],24,seme=5,nv=130,nu=300);F.add('camice',v,'#eee7d8','lino','corpo',uv)
    # piviale: mantello aperto davanti, con stoloni ricamati e fermaglio
    nv,nu=130,300;yy=np.linspace(2.115,.06,nv);ap=.20+.30*sm(1.9,0,yy);U=np.linspace(0,1,nu)[None]*(2*np.pi-2*ap[:,None])+ap[:,None];from scipy.interpolate import PchipInterpolator as I
    R=I([.06,.5,1.1,1.5,1.8,1.98,2.08,2.115],[.90,.84,.72,.64,.575,.47,.31,.22])(yy)[:,None];A=(.16*sm(1.7,.1,yy))[:,None];on=(.5+.5*np.cos(17*U+.9*np.sin(2*U)))**.75;r=R*(1+A*(on-.5));Y=np.repeat(yy[:,None],nu,1);P=np.stack([r*np.sin(U),Y,r*np.cos(U)*.88],-1);pv,pt=griglia(P,False);F.add('piviale',(pv,pt[:,::-1]),'#a5182a','broccato','corpo',np.stack([U/(2*np.pi),Y],-1).reshape(-1,2))
    for k,c in((0,'s'),(nu-1,'d')):
        L=P[:,k];s=1 if k==0 else -1;W=np.stack([L+V(s*.0,0,.012),L+V(s*.10,0,-.012)+V(0,0,.012)],1);n_=26;q=np.linspace(0,1,n_)[None,:,None];S=W[:,:1]*(1-q)+W[:,1:]*q;S[...,2]+=.018*np.sin(np.pi*q[...,0]);S[...,0]-=s*.055;vv,tt=griglia(S,False);uu=np.stack([np.repeat(q[...,0],nv,0),Y[:,:n_]],-1).reshape(-1,2);F.add('stolone_'+c,(vv,tt if s>0 else tt[:,::-1]),'#d9a441','ricamo','corpo',uu)
    F.add('fermaglio',unisci(palla((0,1.90,.445),.085,14,(1.1,1,.35)),*[palla((np.cos(q)*.09,1.90+np.sin(q)*.082,.45),.018,8) for q in np.linspace(0,5.7,10)]),'#d9a441','oro');F.add('gemma',palla((0,1.90,.475),.036,12,(1,1,.6)),'#1f4fa0','gemma')
    # tiara a tre corone
    b=tornio([(0,.285),(.05,.315),(.2,.335),(.4,.325),(.58,.27),(.72,.18),(.80,.09),(.835,.001)],72,1,1.03);F.add('tiara',(b[0]*V(1,1,1)+V(0,2.66,-.02),b[1]),'#f1ebdd','lino','testa');L=[];G=[]
    for y,r,h_ in((.05,.325,.105),(.30,.342,.10),(.53,.295,.09)):
        u=np.linspace(0,2*np.pi,65);L+= [tubo(np.stack([np.sin(u)*r,np.full(65,y),np.cos(u)*r*1.03],-1),.018,8),tubo(np.stack([np.sin(u)*r,np.full(65,y+.055),np.cos(u)*r*1.03],-1),.010,8)]
        for i in range(12):
            q=i/12*2*np.pi;c=V(np.sin(q)*r,y+.075,np.cos(q)*r*1.03);L+=[palla(c+V(0,.028,0),.021,8,(1,1.5,1)),palla(c+V(0,.066,0),.012,6)];G.append(palla(V(np.sin(q+.26)*r*1.03,y+.027,np.cos(q+.26)*r*1.06),.017,8))
    L.append(palla((0,.86,0),.032,10));T=unisci(*L);F.add('corone',(T[0]+V(0,2.66,-.02),T[1]),'#dba63f','oro','testa');T=unisci(*G);g=F.add('pietre',(T[0]+V(0,2.66,-.02),T[1]),'#1f4fa0','gemma','testa');g['col'][:]=np.where((np.arange(len(g['v']))//(len(g['v'])//36)%2)[:,None]==1,hx('#a01828'),hx('#1f4fa0'))
    for s in(-1,1):braccio(F,s,(s*.33,1.92,.05),(s*.50,1.56,.28),(s*.17,1.56,.68),col='#a5182a',mat='broccato',polso=('#d9a441','oro'),r=(.17,.15,.088),seme=s+9,manica=1.35,presa=.75,carne='#e6b596',ms=1.05)
    return F
def paggio():
    F=Fig();vd='#2f7d68';testa_vera(F,(0,2.33,.03),'corte','schifanoia-aprile-dettaglio.jpg','#6b3f20','#5a3d22',carne='#edbf9c',taglio='caschetto',collo=.045,largo=.108,occhi_=1.22,uniforme=.85)
    v,uv=veste([(2.03,.13,0),(1.96,.25,0),(1.84,.345,.02),(1.62,.355,.07),(1.42,.305,.08),(1.36,.30,.07),(1.27,.36,.13),(1.12,.42,.19),(.98,.46,.22)],15,seme=3,sz=.84,nv=130,nu=280);F.add('farsetto',v,vd,'velluto','corpo',uv);V0=v[0].reshape(130,280,3)[-2];F.add('orlo',tubo(np.vstack([V0,V0[:1]]),.017,8),'#d9a441','oro')
    u=np.linspace(0,2*np.pi,100);F.add('cintura',unisci(*[tubo(np.stack([.312*np.sin(u),np.full(100,1.375+d),.312*.86*np.cos(u)],-1),.017,8) for d in(-.017,.017)]),'#5a2f1a','cuoio');F.add('collo',tubo(np.stack([.135*np.sin(u),np.full(100,2.03)+.012*np.cos(u),.135*np.cos(u)+.0],-1),.026,10),'#f3ede0','lino')
    F.add('bottoni',unisci(*[palla((0,1.94-i*.085,.225+.068*min(i,1.0)+.012*i*(i<2)),.017,8) for i in range(6)]),'#d9a441','oro')
    f=lambda q:.02*np.sin(5*q)+.015*np.sin(9*q+1);b=tornio([(-.01,.285),(0,.315),(.045,.338),(.095,.334),(.115,.315),(.13,.318),(.20,.335),(.26,.305),(.295,.22),(.305,.12),(.300,.001)],84,1,1.03,f);bv=b[0].copy();y=bv[:,1].copy();bv[:,2]-=.22*y;bv[:,0]+=.25*y*sm(.1,.3,y);F.add('berretto',(bv+V(0,2.53,.0),b[1]),'#a81f2b','velluto','testa')
    P=np.array([(.24,2.63,.12),(.36,2.78,.02),(.42,2.96,-.12),(.40,3.1,-.28),(.33,3.16,-.42)]);t=np.linspace(0,1,40);Q=np.stack([np.interp(t,np.linspace(0,1,5),P[:,i]) for i in range(3)],-1);from scipy.ndimage import gaussian_filter1d as g1;Q=g1(Q,3,axis=0,mode='nearest');wd=.055*np.sin(np.pi*np.clip(t*.93+.05,0,1))**.7;S=np.stack([Q+V(1,.4,.3)*wd[:,None]*k+V(0,1,0)*(-.02*k*k) for k in np.linspace(-1,1,9)],1);S+=.007*np.sin(t*95)[:,None,None]*np.abs(np.linspace(-1,1,9))[None,:,None];vv,tt=griglia(S,False);F.add('piuma',unisci((vv,tt),(vv-V(0,0,.004),tt[:,::-1]),tubo(Q,.007,6)),'#f6f1e6','pelo','testa')
    for s,c in((-1,'#a81f2b'),(1,'#efe6d2')):
        k='s' if s<0 else 'd';co=mesh(lambda p:su(cap(p,(0,.0,0),(0,-.47,.015),.125,.088),ell(p,(0,-.05,-.03),(.13,.13,.13)),.06),(-.18,-.62,-.2),(.18,.18,.2),.013);ga=mesh(lambda p:su(su(cap(p,(0,0,0),(0,-.44,0),.086,.056),ell(p,(0,-.15,-.032),(.075,.15,.07)),.05),sfera(p,(0,.0,.02),.082),.04),(-.15,-.55,-.15),(.15,.13,.15),.011);sc=mesh(lambda p:su(ell(p,(0,-.475,.02),(.07,.07,.10)),ell(p,(0,-.505,.13),(.058,.042,.115)),.05),(-.1,-.57,-.12),(.1,-.38,.27),.01)
        an=V(s*.145,1.02,0);gi=an+V(0,-.47,.015);F.add('coscia_'+k,(co[0]+an,co[1]),c,'lino','coscia_'+k);F.piv['coscia_'+k]=an;F.add('gamba_'+k,(ga[0]+gi,ga[1]),c,'lino','gamba_'+k);F.piv['gamba_'+k]=gi;F.add('scarpa_'+k,(sc[0]+gi,sc[1]),'#3a2016','cuoio','gamba_'+k)
    for s in(-1,1):braccio(F,s,(s*.29,1.87,0),(s*.44,1.47,.10),(s*.215,1.45,.47),r=(.125,.115,.075),col='#f1eadb' if 0 else vd,mat='velluto',manica=1.35,polso=('#f3ede0','lino'),seme=s+20,presa=.45,carne='#ecbc9a',ms=.95)
    # registro aperto fra le mani
    L=[];Pg=[];Rg=[]
    for s in(-1,1):
        q=np.linspace(0,1,14);x=s*q*.25;z=.035*np.sin(np.pi*q)*1.0+.03*q;S=np.stack([np.stack([x,np.full(14,yy),z],-1) for yy in np.linspace(-.18,.18,8)]);vv,tt=griglia(S,False);tt=tt if s>0 else tt[:,::-1];Pg+=[(vv+V(0,0,.018),tt)];L+=[unisci((vv*V(1.07,1.07,1)-V(0,0,.006),tt),(vv*V(1.07,1.07,1)-V(0,0,.02),tt[:,::-1]))]
        for i in range(7):yy=.13-i*.04;a=np.linspace(.14,.88-.25*(i==6),12);Rg.append(tubo(np.stack([s*a*.25,yy+.003*np.sin(a*70),.035*np.sin(np.pi*a)+.03*a+.022],-1),.0035,5))
    a=-.95;M=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);
    for n,x,c,m in(('reg_cop',unisci(*L),'#6d2f1c','cuoio'),('reg_pag',unisci(*Pg),'#f4ead2','lino'),('reg_righe',unisci(*Rg),'#4a3226','cuoio')):F.add(n,(x[0]@M.T+V(0,1.485,.60),x[1]),c,m,'registro')
    F.piv['registro']=V(0,1.485,.6);return F
def maurelio():
    F=Fig();testa_vera(F,(0,2.47,.03),'maur','tura-maurelio.jpg','#4a3020','#54381f',carne='#e6b896',uniforme=.9,luce=.8,naso=.85,taglio='corto',collo=.05,largo=.122)
    v,uv=veste([(2.10,.18,0),(1.98,.38,0),(1.7,.44,.03),(1.2,.47,.08),(.6,.54,.13),(.05,.62,.17)],22,seme=8,nv=130,nu=300);F.add('camice',v,'#e8c7b4','lino','corpo',uv);nv,nu=130,300;yy=np.linspace(2.115,.06,nv);ap=.26+.26*sm(1.9,0,yy);U=np.linspace(0,1,nu)[None]*(2*np.pi-2*ap[:,None])+ap[:,None];from scipy.interpolate import PchipInterpolator as I
    R=I([.06,.5,1.1,1.5,1.8,1.98,2.08,2.115],[.86,.80,.69,.61,.55,.45,.30,.22])(yy)[:,None];A=(.16*sm(1.7,.1,yy))[:,None];on=(.5+.5*np.cos(16*U+.9*np.sin(2*U+1)))**.75;r=R*(1+A*(on-.5));Y=np.repeat(yy[:,None],nu,1);P=np.stack([r*np.sin(U),Y,r*np.cos(U)*.88],-1);pv,pt=griglia(P,False);F.add('piviale',(pv,pt[:,::-1]),'#23479c','broccato','corpo',np.stack([U/(2*np.pi),Y],-1).reshape(-1,2))
    for k,c in((0,'s'),(nu-1,'d')):
        L=P[:,k];s=1 if k==0 else -1;n_=26;q=np.linspace(0,1,n_)[None,:,None];S=(L+V(0,0,.012))[:,None]*(1-q)+(L+V(s*.10,0,0))[:,None]*q;S[...,2]+=.018*np.sin(np.pi*q[...,0]);S[...,0]-=s*.055;vv,tt=griglia(S,False);F.add('stolone_'+c,(vv,tt if s>0 else tt[:,::-1]),'#d9a441','ricamo','corpo',np.stack([np.repeat(q[...,0],nv,0),Y[:,:n_]],-1).reshape(-1,2))
    F.add('fermaglio',palla((0,1.86,.44),.08,14,(1.1,1,.35)),'#d9a441','oro')
    # mitra: due cuspidi
    for s,n in((1,'av'),(-1,'re')):
        a=np.linspace(-1.5,1.5,60);h_=.30+.42*np.clip(1-np.abs(a)/1.5,0,1)**.8;q=np.linspace(0,1,24)[:,None];Yy=q*h_[None];rr=.318-.02*q**2-.0*q;X=np.sin(a)[None]*rr*(1-.15*q*np.abs(np.sin(a))[None]);Z=s*(np.cos(a)[None]*rr*1.03*(1-.62*q**1.6)+.0);vv,tt=griglia(np.stack([X,Yy,Z],-1),False);tt=tt if s>0 else tt[:,::-1];nn=normali(vv,tt);F.add('mitra_'+n,unisci((vv,tt),(vv-nn*.012,tt[:,::-1])),'#f3ede0','lino','testa');F.p['mitra_'+n]['v']+=V(0,2.65,-.01);e=np.stack([X[-1],Yy[-1],Z[-1]],-1);m_=np.stack([X[:,30],Yy[:,30],Z[:,30]+s*.006],-1);b_=np.stack([X[1],Yy[1]+.02,Z[1]],-1)*V(1.02,1,1.02);T=unisci(tubo(e,.014,8),tubo(m_,.024,8),tubo(b_,.028,8));F.add('fregi_'+n,(T[0]+V(0,2.65,-.01),T[1]),'#dba63f','oro','testa')
    for s in(-1,1):braccio(F,s,(s*.35,1.93,.05),(s*(.56 if s>0 else .46),1.55,.18),((.62,1.62,.52) if s>0 else (-.2,1.62,.60)),col='#23479c',mat='broccato',polso=('#d9a441','oro'),r=(.17,.15,.088),seme=s+31,manica=1.4,presa=.85 if s>0 else .1,carne='#dba888',ms=1.05)
    P=[(.60,.05,.55),(.60,3.0,.55)]+[(.60+.16*np.sin(a)*(1-a/11),3.0+.17*(1-np.cos(a))*1.0+.10*min(a,1.5),.55) for a in np.linspace(.2,5.6,26)];w=np.linspace(0,1,2);T=tubo(np.vstack([np.linspace(P[0],P[1],30),P[2:]]),.024,10);F.add('pastorale',T,'#dba63f','oro','braccio_d');F.add('nodo',unisci(palla((.60,2.92,.55),.05,10),palla((.60,2.55,.55),.035,10)),'#dba63f','oro','braccio_d');return F
def corte(i):
    C=[('#2c6b5c','#caa24a',.3,1.1,'#5b3a22',.4),('#6a3a78','#e6d9c2',.8,1.5,'#30201a',.7),('#7d1f2a','#d8c8a8',.5,1.2,'#7a4a28',.55),('#27508f','#d9b45a',.15,.8,'#2a1c16',.2),('#b77a28','#6b1f28',.9,1.3,'#8c7f74',.85)][i];F=Fig();v_=[('c1','schifanoia-marzo.jpg','#c49a5a'),('c4','schifanoia-aprile-palio.jpg','#4a3324'),('c3','schifanoia-aprile-palio.jpg','#6b4a2a'),('corte','schifanoia-aprile-dettaglio.jpg','#b07a3e'),('giov','schifanoia-aprile-dettaglio-960.jpg','#7a5230')][i];testa_vera(F,(0,2.45,.03),v_[0],v_[1],v_[2],['#4a3020','#4d4a3a','#3d3a36','#4a3020','#5a4a38'][i],carne=['#e2ae8b','#d9a27e','#e8b896','#e6b898','#e0ab8a'][i],taglio=['onde','caschetto','onde','caschetto','caschetto'][i],uniforme=.7,h=.0125)
    v,uv=veste([(2.12,.16,0),(2.04,.31,0),(1.92,.43,.01),(1.68,.455,.06),(1.42,.42,.09),(1.32,.41,.09),(1.15,.47,.13),(.6,.58,.19),(.06,.66,.23)],17,seme=40+i,nv=110,nu=260);F.add('veste',v,C[0],'broccato' if i%2 else 'velluto','corpo',uv);u=np.linspace(0,2*np.pi,90);F.add('collo',pelliccia(np.stack([.225*np.sin(u),np.full(90,2.075),.205*np.cos(u)],-1),.05,i),C[1],'pelo');F.add('cintura',tubo(np.stack([.425*np.sin(u),np.full(90,1.34),.425*.86*np.cos(u)],-1),.03,8),'#4a2a18','cuoio')
    A=[[(-.02,.29),(0,.335),(.07,.355),(.12,.33),(.13,.32),(.3,.33),(.37,.26),(.39,.1),(.385,.001)],[(-.02,.29),(0,.34),(.06,.40),(.14,.42),(.20,.36),(.235,.2),(.24,.001)],[(-.02,.29),(.01,.325),(.2,.33),(.42,.30),(.50,.22),(.525,.1),(.525,.001)]][i%3];f=lambda q:.02*np.sin(4*q+i)+.012*np.sin(9*q);b=tornio(A,84,1,1.03,f);bv=b[0].copy();bv[:,2]-=.16*bv[:,1];F.add('berretto',(bv+V(0,2.63,0),b[1]),['#7d1f2a','#2a2430','#2c3f6e','#7d1f2a','#2c6b5c'][i],'velluto','testa')
    for s in(-1,1):braccio(F,s,(s*.34,1.93,0),(s*.52,1.5,.08),(s*.07,1.42,.45+.03*s),r=(.15,.135,.10),col=C[0],mat='broccato' if i%2 else 'velluto',polso=(C[1],'pelo'),seme=s+50+i,presa=.35)
    return F
def abbassa(F,dy=-.11):
    for p in F.p.values():
        if p['g']=='testa' or p['g'][:5] in('occhi','palp_','cigli'):p['v'][:,1]+=dy
    for k in F.piv:
        if k=='testa' or k[:5] in('occhi','palp_','cigli'):F.piv[k]=F.piv[k]+V(0,dy,0)
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,f in dict(borso=borso,paggio=paggio,maurelio=maurelio,**({} if len(_s.argv)>1 else {'papa':papa,**{f'corte{i}':(lambda i=i:corte(i)) for i in range(5)}})).items():
        t=time.time();F=abbassa(f());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),sum(len(p['t']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
