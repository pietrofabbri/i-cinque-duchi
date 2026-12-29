"""La figura nuova del film prima della tappa 3-23: Tommaso d'Aquino.
Volto, tonsura col ciuffo davanti, abito bianco e cappa nera dal polittico di Carlo Crivelli, 1476, dipinto due secoli dopo la sua morte (National Gallery, Londra).
python3 figure323.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, tommaso nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def tommaso():
    F=Fig();O=V(0,2.47,.03);ca='#d8a27a';ne='#2a2730';bi='#efe8da';ch='#3a2c24';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'tommaso','tommaso-crivelli.jpg',ch,'#33291f',carne=ca,taglio='niente',collo=.065,largo=.128,uniforme=.9,luce=.5)
    def corona(p):   # la corona di capelli della tonsura, rasata sopra e sotto
        a=np.abs(np.arctan2(p[...,0],p[...,2]+.045));y=p[...,1];d=np.abs(ell(p,(0,.062,-.042),(.282,.310,.312)))-.026
        su_=np.interp(a,[0,.25,.7,1.6,3.15],[.292,.285,.262,.215,.175]);giu=np.interp(a,[0,.22,.42,.75,1.2,1.7,3.15],[.222,.226,.246,.205,.095,.035,.0]);return np.maximum(np.maximum(d,y-su_),giu-y)+.0035*np.sin(a*60+y*30)
    attacca(F,'capelli',corona,(-.38,-.10,-.42),(.38,.42,.36),.0075,O,ch,'pelo')
    PV=[(2.05,.17,0),(1.98,.35,0),(1.86,.46,.005),(1.60,.50,.02),(1.30,.52,.04),(.95,.55,.08),(.55,.59,.11),(.12,.64,.14)]
    v,uv=veste(PV,14,seme=323,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,bi,'lino','corpo',uv)
    # lo scapolare: una striscia bianca davanti
    y=np.linspace(1.95,.26,60);x=np.linspace(-1,1,16);R=np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])
    for s in(-1,1):F.add('orlo_'+str(s),tubo(np.stack([np.full(60,s*.19),y,np.sqrt(np.maximum(.01,R**2-.19**2))*.87+.025],-1),.011,8),'#c9bfae','lino','corpo')
    prof=[(2.09,.18,0),(2.0,.36,0),(1.88,.485,.0),(1.62,.56,.0),(1.30,.60,-.01),(.95,.645,-.02),(.55,.69,-.02),(.20,.74,-.02)]
    v2,uv2=veste(prof,14,seme=324,sz=.90,nv=140,nu=300,prof_p=.09);vv,tt=v2;c=vv[tt].mean(1);ap=np.interp(c[:,1],[.2,1.2,1.8,2.0],[.40,.36,.24,.06]);k=~((c[:,2]>0)&(np.abs(c[:,0])<ap))&(c[:,1]<2.06);tm=tt[k];F.add('cappa',(vv,tm),ne,'velluto','corpo',uv2);F.add('fodera',(vv*np.array([.975,1,.975]),tm[:,::-1]),'#3a3640','lino','corpo')
    # il cappuccio nero posato sulle spalle
    for i,(r,h,k_) in enumerate(((.235,2.085,.075),(.30,2.02,.070))):F.add('cappuccio'+str(i),tubo(np.stack([r*np.sin(u),h-.05*np.cos(u)+.012*np.sin(u*5),.0+r*.95*np.cos(u)],-1),k_,14),ne,'velluto','corpo')
    F.add('bianco',tubo(np.stack([.168*np.sin(u),2.135-.02*np.cos(u),.02+.168*np.cos(u)],-1),.020,10),bi,'lino','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.375,1.88,0),(s*.57,1.48,.12),(s*.31,1.38,.46),r=(.175,.165,.125),col=ne,mat='velluto',polso=(bi,'lino'),seme=s+323,manica=1.10,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,tommaso=tommaso).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
