"""Da un ritratto dipinto a un volto in tre dimensioni.
1. leggi.py trova 478 punti del volto nel dipinto (MediaPipe Face Landmarker);
2. qui il volto si raddrizza, si completa con la metà meglio visibile e diventa una superficie liscia;
3. il colore viene dal dipinto stesso, in una tessera 512x512 (u = angolo attorno alla testa, v = altezza)."""
import numpy as np
from PIL import Image
from scipy.optimize import linear_sum_assignment
from scipy.interpolate import LinearNDInterpolator,RBFInterpolator
from scipy.ndimage import gaussian_filter,distance_transform_edt,map_coordinates
from scipy.spatial import cKDTree
import os;_d=os.path.dirname(os.path.abspath(__file__));QUI=_d+'/punti/';RIT=_d+'/ritratti/';_t=np.load(QUI+'topo.npz');TRI=_t['t'];OVALE=_t['ov'];N=468
OC_D=[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246];OC_S=[263,249,390,373,374,380,381,382,362,398,384,385,386,387,388,466]
AS=(0.,-.03)       # asse della testa: x, z
TH=1.75;Y0,Y1=-.36,.24   # la tessera copre angoli da -TH a TH e altezze da Y0 a Y1
def uv_di(p):return np.stack([(np.arctan2(p[...,0]-AS[0],p[...,2]-AS[1])/TH+1)/2,(p[...,1]-Y0)/(Y1-Y0)],-1)
def dritto(npz):
    d=np.load(npz);L=d['L'][:N].copy();M=d['M'];P=np.stack([L[:,0],-L[:,1],-L[:,2]],-1);R=M[:3,:3];R=R/np.linalg.norm(R,axis=0);Q=(P-P.mean(0))@R;return L,Q,R
_sp=None
def specchio():
    global _sp
    if _sp is None:
        A=np.mean([(lambda q:q/np.std(q))(dritto(QUI+n+'.npz')[1]) for n in('borso','maur','corte','giov')],0);B=A*[-1,1,1]
        for _ in range(8):
            D=((A[:,None]-B[None])**2).sum(-1);i,j=linear_sum_assignment(D);t=(A-B[j]).mean(0);B=B+t
        _sp=j
    return _sp
def simmetrico(npz):
    """un volto è quasi simmetrico: si cercano la rotazione e la profondità che lo rendono tale"""
    from scipy.optimize import minimize
    from scipy.spatial.transform import Rotation as Ro
    d=np.load(npz);L=d['L'][:N].copy();_,Q0,R0=dritto(npz);sp=specchio();P=np.stack([L[:,0],-L[:,1],-L[:,2]],-1);P-=P.mean(0)
    def f(a):
        R=R0@Ro.from_euler('yz',a[:2]).as_matrix();Q=(P*[1,1,a[2]])@R;E=Q-Q[sp]*[-1,1,1];E-=E.mean(0)*[1,0,0];return (E**2).sum()/((Q-Q.mean(0))**2).sum()+.02*(a[2]-1.1)**2
    r=min((minimize(f,[y,0,1.1],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-7,maxiter=600)) for y in(-.3,0,.3)),key=lambda r:r.fun);a=r.x;R=R0@Ro.from_euler('yz',a[:2]).as_matrix();print(npz[-12:],'asimmetria',round(f([0,0,1]),4),'->',round(r.fun,4),a.round(2));Pz=P*[1,1,a[2]];return L,Pz@R,R
def liscia(v,t,uv,n=2):
    """suddivisione di Loop, con i bordi tenuti"""
    for _ in range(n):
        e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);E,inv,c=np.unique(e,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel();nt=len(t);op=np.concatenate([t[:,2],t[:,0],t[:,1]]);A=np.hstack([v,uv]);S=np.zeros((len(E),A.shape[1]));np.add.at(S,inv,A[op]);m=(A[E[:,0]]+A[E[:,1]])/2;I=c==2;m[I]=.375*(A[E[I,0]]+A[E[I,1]])+.125*S[I]
        nb=np.zeros_like(A);k=np.zeros(len(A));[np.add.at(nb,E[:,a],A[E[:,b]]) for a,b in((0,1),(1,0))];[np.add.at(k,E[:,a],1) for a in(0,1)];bo=np.zeros(len(A),bool);B=E[c==1];bo[B.ravel()]=1;be=np.where(k>3,3/(8*np.maximum(k,1)),3/16)[:,None];W=A*(1-k[:,None]*be)+nb*be;nb2=np.zeros_like(A);[np.add.at(nb2,B[:,a],A[B[:,b]]) for a,b in((0,1),(1,0))];W[bo]=.75*A[bo]+.125*nb2[bo]
        q=len(A)+inv.reshape(3,nt);t=np.concatenate([np.stack([t[:,0],q[0],q[2]],-1),np.stack([t[:,1],q[1],q[0]],-1),np.stack([t[:,2],q[2],q[1]],-1),np.stack([q[0],q[1],q[2]],-1)]);A=np.vstack([W,m]);v=A[:,:3];uv=A[:,3:]
    return v,t,uv
def leggi(npz,foto,ipd=.194,occhi=1.12,simm=.75,luce=.65,pulisci=1.,uniforme=.35,naso=0,profilo=None):
    """restituisce dict: v,t (volto, occhi aperti), occhi [(centro, raggio, larghezza)], tessera, pelle"""
    L,Q,R=simmetrico(npz);sp=specchio();n=np.zeros_like(Q);a=np.cross(Q[TRI[:,1]]-Q[TRI[:,0]],Q[TRI[:,2]]-Q[TRI[:,0]]);[np.add.at(n,TRI[:,i],a) for i in range(3)];n/=np.linalg.norm(n,axis=1)[:,None]
    if n[1,2]<0:n=-n
    vis=np.clip((n@R.T)[:,2],0,1)           # quanto si vede ogni punto nel dipinto
    lato=1 if vis[Q[:,0]>0].sum()>vis[Q[:,0]<0].sum() else -1
    W=vis**2+.02;Qs=Q[sp]*[-1,1,1];s0=(Q-Qs).mean(0)*[1,0,0];Qs=Qs+s0;w=(W/(W+W[sp]))[:,None];F=Q*w+Qs*(1-w);F=(F+(F[sp]*[-1,1,1]))/2 if simm>=1 else F
    F[:,0]-=np.median((F[:,0]+F[sp,0])/2);Fm=F[sp]*[-1,1,1];F=F*(1-simm/2)+Fm*simm/2
    cd,cs=F[OC_D].mean(0),F[OC_S].mean(0);k=ipd/np.linalg.norm(cd-cs);F*=k;cd*=k;cs*=k;F[:,1]+=.02-(cd[1]+cs[1])/2
    F[:,2]+=.255-F[[6,197,195]][:,2].mean()     # radice del naso alla profondità della testa
    if profilo is not None:F=profilo(F)
    for O in(OC_D,OC_S):
        c=F[O].mean(0);d=np.linalg.norm((F-c)[:,:2],axis=1);g=np.exp(-(d/.075)**2)[:,None];F+=(F-c)*(occhi-1)*g*[1,1,.0]
    sd,ss=set(OC_D),set(OC_S);aperti=np.array([not(set(x)<=sd or set(x)<=ss) for x in TRI.tolist()]);t=TRI[aperti]
    v,t,px=liscia(F.copy(),t,L[:,:2].copy());oc=[]
    for O in(OC_D,OC_S):
        P=F[O];c=P.mean(0);la=np.ptp(P[:,0]);r=la*.60;oc.append((np.array([c[0],c[1],P[:,2].mean()+.012-r]),r,la,np.ptp(P[:,1])))
    # ---- tessera di colore ----
    I=np.asarray(Image.open(foto).convert('RGB'),float)/255;I=I**2.2;H=W_=512;vt,tt,pt=liscia(F.copy(),TRI.copy(),np.hstack([L[:,:2],L[sp,:2]]),2);u=uv_di(vt);nn=np.zeros_like(vt);a=np.cross(vt[tt[:,1]]-vt[tt[:,0]],vt[tt[:,2]]-vt[tt[:,0]]);[np.add.at(nn,tt[:,i],a) for i in range(3)];nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9;nn*=np.sign(nn[1,2]);ve=np.clip((nn@R.T)[:,2],0,1);vm=np.clip(((nn*[-1,1,1])@R.T)[:,2],0,1)
    gy,gx=np.mgrid[0:H,0:W_];G=np.stack([(gx+.5)/W_,(gy+.5)/H],-1);X=LinearNDInterpolator(u,np.hstack([pt,ve[:,None],vm[:,None],vt[:,:1]]))(G);ok=np.isfinite(X[...,0])
    pre=lambda a,b:np.stack([map_coordinates(I[...,c],[np.nan_to_num(b)-.5,np.nan_to_num(a)-.5],order=1,mode='nearest') for c in range(3)],-1)
    A,B=pre(X[...,0],X[...,1]),pre(X[...,2],X[...,3]);q=np.nan_to_num(X[...,4]);qm=np.nan_to_num(X[...,5]);w=np.clip((q-qm)*4+.5,0,1);w=np.where(ok,w,.5);w=gaussian_filter(w,5)[...,None];C=A*w+B*(1-w)
    # via la luce del dipinto: si appiattisce il chiaroscuro largo, restano rughe, labbra, sopracciglia
    dst=distance_transform_edt(ok);m=(dst>7).astype(float);Y=C@[.3,.6,.1];sg=38;lf=gaussian_filter(Y*m,sg)/np.maximum(gaussian_filter(m,sg),1e-4);med=np.median(Y[m>0]);C=C*((med/np.maximum(lf,.02))**luce)[...,None]
    pelle=np.median(C[(m>0)&(Y>np.percentile(Y[m>0],35))],0)
    # fuori dal volto: pelle media, con una sfumatura
    f=np.clip((dst-4)/26,0,1);f=(f*f*(3-2*f))[...,None];low=np.stack([gaussian_filter(C[...,c]*m,30)/np.maximum(gaussian_filter(m,30),1e-3) for c in range(3)],-1);far=np.clip(gaussian_filter(m,40)*2,0,1)[...,None];base=low*far+pelle*(1-far);C=C*f+base*(1-f)
    C=np.clip(C,0,1)**(1/2.2)
    if pulisci:   # macchie e screpolature dell'affresco: via le piccole, restano le linee disegnate
        from skimage.restoration import denoise_bilateral as db;from skimage.color import rgb2lab,lab2rgb
        A_=rgb2lab(C);l=A_[...,0];chiare=np.maximum(l-gaussian_filter(l,9),0);A_[...,0]=l-chiare*.5;A_[...,0]=db(A_[...,0]/100,sigma_color=.05*pulisci,sigma_spatial=4)*100
        labbra=np.exp(-((G[...,0]-.5)/.085)**4-((G[...,1]-uv_di(F[[13,14]]).mean(0)[1])/.045)**4);u_=uniforme*(1-labbra)
        for c in range(3):b=gaussian_filter(A_[...,c],12);A_[...,c]-=u_*(b-gaussian_filter(b,55))
        if naso:   # ombra dipinta sul dorso del naso e sotto: la luce la fa già il gioco
            y=uv_di(F[[6,1,2,0]])[:,1];m_=np.exp(-((G[...,0]-.5)/.055)**4)*(1/(1+np.exp((y[2]-.012-G[...,1])/.006)))*(1/(1+np.exp((G[...,1]-y[0]-.02)/.02)))+np.exp(-((G[...,0]-.5)/.022)**4-((G[...,1]-(y[2]+y[3])/2)/(.62*(y[2]-y[3])))**4);m_=np.clip(gaussian_filter(m_,3),0,1)*naso
            for c in range(3):A_[...,c]=A_[...,c]*(1-m_)+m_*(np.median(A_[...,c][dst>40])+(.35*(A_[...,c]-gaussian_filter(A_[...,c],6))))
        for c in(1,2):A_[...,c]=.35*gaussian_filter(A_[...,c],2.5)+.65*gaussian_filter(A_[...,c],11)
        C=np.clip(lab2rgb(A_),0,1)
    return dict(F=F,v=v,t=t,occhi=oc,C=C,pelle=np.clip(pelle,0,1)**(1/2.2))
if __name__=='__main__':
    import sys
    for n,f in(('borso','schifanoia-aprile-dettaglio'),('maur','tura-maurelio'),('corte','schifanoia-aprile-dettaglio'),('giov','schifanoia-aprile-dettaglio-960')):
        d=leggi(QUI+n+'.npz',RIT+f+'.jpg');Image.fromarray((d['C'][::-1]*255).astype('uint8')).save(QUI+n+'_tex.png');print(n,len(d['v']),d['v'].min(0).round(3),d['v'].max(0).round(3),[(o[0].round(3),round(o[1],3),round(o[2],3),round(o[3],3)) for o in d['occhi']],d['pelle'].round(2))
