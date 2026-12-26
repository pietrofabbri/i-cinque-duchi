"""Salinguerra Torelli nel 1240: oltre settant'anni, cotta di maglia col cappuccio, sopravveste lunga senza stemma (lo stemma non è noto)."""
from figure import *
import pickle,time
def maglia_col(v,c1='#5f6672',c2='#c3cad4',p=.036):
    a=np.arctan2(v[:,0],v[:,2]);r=np.floor(v[:,1]/p);k=np.sin(a*26+r*np.pi)*.5+.5;h=np.abs(v[:,1]/p-r-.5)*2;m=np.clip(k*1.2-h*.7,0,1)[:,None];return hx(c1)*(1-m)+hx(c2)*m
def salinguerra():
    F=Fig();cc='#dcd8cf';testa(F,(0,2.47,.03),carne='#d9a27e',capelli=cc,eta=1.0,grasso=.12,naso=1.55,occhi='#4d5a66',taglio='corto',barba=cc,sorriso=-.05)
    del F.p['capelli'];b=F.p['barba']['v'];y0=2.47-.24;m=b[:,1]<y0;b[m,1]=y0+(b[m,1]-y0)*.62
    # cappuccio di maglia, con l'apertura per il viso, che scende sulle spalle
    def cuf(p):
        q=p.copy();y=p[...,1];r=np.sqrt(p[...,0]**2+((p[...,2]+.03)/1.0)**2);d=ell(p,(0,.05,-.035),(.312,.318,.322))
        d=np.where(y<.05,r-.314-.02*np.sin(np.clip((-y)/.3,0,1)*np.pi),d);giu=ell(p,(0,-.62,-.02),(.47,.33,.40));d=su(np.maximum(d,-.42-y),giu,.09);d=np.maximum(d,-.60-y)
        ap=np.sqrt((p[...,0]/.205)**2+((y+.045)/np.where(y>-.045,.225,.27))**2)-1;ap=np.maximum(ap*.2,-(p[...,2]-.03));d=ss(d,ap,.022)
        d=np.maximum(d,-ell(p,(0,.05,-.035),(.275,.28,.285)));return d+.0035*np.sin(y*175)
    v,t=mesh(cuf,(-.52,-.66,-.50),(.52,.42,.46),.0085);F.add('cappuccio',(v+V(0,2.47,.03),t),maglia_col(v),'oro','testa')
    # la parte sulle spalle resta ferma: si taglia sotto il mento
    p=F.p.pop('cappuccio');yy=p['v'][p['t'],1].mean(1);hi=yy>2.13
    for n,s_,g in(('cuffia',hi,'testa'),('mantellina',~hi,'corpo')):
        T=p['t'][s_];u,i=np.unique(T,return_inverse=True);F.add(n,(p['v'][u],i.reshape(-1,3)),p['col'][u],'oro',g)
    c1='#2f5574'
    v,uv=veste([(2.00,.30,0),(1.93,.395,.0),(1.80,.435,.01),(1.62,.43,.03),(1.42,.40,.06),(1.33,.385,.07),(1.18,.45,.12),(.75,.55,.19),(.34,.62,.24)],13,seme=11,nv=140,nu=300,sz=.84);F.add('veste',v,c1,'lino','corpo',uv)
    v2,_=veste([(1.0,.40,0),(.6,.47,.05),(.17,.52,.06)],15,seme=12,nv=60,nu=300,sz=.84);F.add('usbergo',v2,maglia_col(v2[0]),'oro','corpo')
    u=np.linspace(0,2*np.pi,100);F.add('cintura',tubo(np.stack([.405*np.sin(u),np.full(100,1.34)-.05*np.sin(u+.5),.405*.87*np.cos(u)],-1),.03,8),'#4a2a18','cuoio');F.add('fibbia',tubo([(np.sin(a)*.05,1.315+np.cos(a)*.05,.372) for a in np.linspace(0,6.283,20)],.012),'#c9b070','oro')
    # spada nel fodero, al fianco sinistro (a destra di chi guarda)
    a=V(.45,1.36,.16);z=V(.62,.34,-.30);d=(z-a)/ln((z-a)[None])[0];n=V(0,0,1);x=np.cross(d,n);x/=ln(x[None])[0];w=np.linspace(0,1,14);P=a+(z-a)*w[:,None]
    f=tubo(P,np.r_[np.full(13,.036),.012],8);F.add('fodero',f,'#5a2f1a','cuoio');q=a-d*.05;F.add('spada',unisci(tubo([q-V(0,.03,.16),q+V(0,.03,.16)],.017,8),palla(a-d*.33,.042,10,(1,1,.6))),'#d5dae2','oro');F.add('impugnatura',tubo([q,q-d*.24],.02,8),'#3a1d14','cuoio')
    for s in(-1,1):
        braccio(F,s,(s*.37,1.93,0),(s*.56,1.52,.06),(s*.44,1.17,.27),r=(.165,.145,.095),col='#9aa1ac',mat='oro',polso=('#4a2a18','cuoio'),seme=s+61,manica=1.12,ms=1.08,carne='#d9a27e');k='s' if s<0 else 'd';m=F.p['manica_'+k];nn,nu=46,72;I=np.arange(nn*nu);j=I//nu;i=I%nu;kk=((i//2+j)%2)[:,None];m['col']=hx('#69707c')*(1-kk)+hx('#c3cad4')*kk;m['uv']=None
        sc=mesh(lambda p:su(ell(p,(0,.07,.02),(.085,.075,.13)),ell(p,(0,.045,.17),(.07,.05,.13)),.05),(-.12,-.02,-.16),(.12,.18,.34),.012);F.add('scarpa_'+k,(sc[0]+V(s*.2,0,.02),sc[1]),'#3a2016','cuoio','piede_'+k);F.piv['piede_'+k]=V(s*.2,0,0)
    return F
if __name__=='__main__':
    t=time.time();F=abbassa(salinguerra());D=dict(salinguerra=dict(p=F.p,piv=F.piv));print(sum(len(p['v']) for p in F.p.values()),time.time()-t)
    O=pickle.load(open('/home/user/film3/figure.pkl','rb'))
    for i in(0,3,1):D[f'corte{i}']=O[f'corte{i}']
    pickle.dump(D,open('figure.pkl','wb'))
