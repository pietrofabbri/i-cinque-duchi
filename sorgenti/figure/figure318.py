"""La figura nuova del film prima della tappa 3-18: Miguel de Cervantes.
Volto, barba a punta e gorgiera dal ritratto attribuito a Juan de Jauregui (Real Academia Espanola): che sia davvero lui non e' certo. Il vestito e' immaginato.
Scrive figure.pkl e volti.png. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
def cervantes():
    F=Fig();O=V(0,2.47,.03);ca='#dfa884';ne='#2c2a34';ch='#5a4030';bb='#8a7058';bi='#f4eee0';u=np.linspace(0,2*np.pi,240)
    testa_vera(F,tuple(O),'cervantes','cervantes-jauregui.jpg',ch,'#33241c',carne=ca,taglio='niente',collo=.05,largo=.112,uniforme=.88,luce=.45)
    def cuf(p):   # capelli corti e molto stempiati
        a=np.abs(np.arctan2(p[...,0],p[...,2]+.045));y=p[...,1];d=np.abs(ell(p,(0,.062,-.042),(.276,.304,.306)))-.017
        q=np.interp(a,[0,.22,.50,.80,1.05,1.30,1.62,2.05,2.6,3.15],[.262,.288,.312,.300,.20,-.05,.055,-.03,-.15,-.16]);d=np.maximum(d,q-y+.006*np.sin(a*70));return d+.004*np.sin(p[...,0]*120+y*40)*np.sin(p[...,2]*110)
    attacca(F,'capelli',cuf,(-.34,-.22,-.40),(.34,.44,.34),.0075,O,ch,'pelo')
    barba(F,O,bb,giu=.36,largo=.185)
    PV=[(2.05,.17,0),(1.98,.33,0),(1.86,.43,.005),(1.60,.44,.02),(1.36,.41,.03),(1.10,.46,.08),(.86,.50,.10)]
    v,uv=veste(PV,16,seme=318,sz=.87,nv=130,nu=320,prof_p=.05);F.add('veste',v,ne,'velluto','corpo',uv)
    # gorgiera a cannelli
    r=np.linspace(.17,.40,14);P=np.stack([np.stack([q*np.sin(u),2.075-.05*(q-.17)/.23*np.cos(u)*.8+(.012+.034*(q-.17)/.23)*np.sin(u*20),.02+q*.92*np.cos(u)],-1) for q in r]);g1,t1=griglia(P,False);G=P.copy();G[...,1]-=.030;g2,t2=griglia(G,False);F.add('gorgiera',(g1,t1),bi,'lino','corpo');F.add('gorgiera2',(g2,t2[:,::-1]),bi,'lino','corpo');F.add('orlo',tubo(P[-1]-V(0,.014,0),.020,8),bi,'lino','corpo')
    w=np.linspace(0,2*np.pi,100);F.add('cintura',tubo(np.stack([.425*np.sin(w),np.full(100,1.34),.02+.425*.87*np.cos(w)],-1),.024,8),'#5a3a24','cuoio','corpo')
    for k in range(6):F.add('bottone%d'%k,palla((0,1.92-k*.09,np.interp(1.92-k*.09,[1.36,1.60,1.86,1.98],[.41,.44,.43,.33])*.87+.045),.018,10),'#c9a050','oro','corpo')
    from figure15 import gambe
    gambe(F,'#3a3440','#4a4450','#2a2018')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.345,1.88,0),(s*.53,1.48,.10),(s*.31,1.38,.44),r=(.155,.135,.100),col=ne,mat='velluto',polso=(bi,'lino'),seme=s+318,manica=1.10,presa=p,ms=1.0,carne=ca)
    return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,cervantes=cervantes).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
