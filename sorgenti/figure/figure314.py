"""La figura nuova del film prima della tappa 3-14: Niccolò Machiavelli.
Volto, capelli cortissimi con la punta sulla fronte, veste nera, maniche rosse e colletto dal ritratto di Santi di Tito, dipinto dopo la sua morte (Palazzo Vecchio).
python3 figure314.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, machiavelli nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def machiavelli():
    F=Fig();O=V(0,2.47,.03);ca='#dda67c';ne='#2b2630';ro='#b3262c';ch='#2f231d';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'machiavelli','machiavelli-santi-di-tito.jpg',ch,'#3a2a20',carne=ca,taglio='niente',collo=.05,largo=.112,uniforme=.9,luce=.45)
    def cuf(p):   # capelli rasati: attaccatura a punta al centro, stempiata ai lati, basetta davanti all'orecchio
        a=np.abs(np.arctan2(p[...,0],p[...,2]+.045));y=p[...,1];d=np.abs(ell(p,(0,.062,-.042),(.274,.302,.304)))-.016
        q=np.interp(a,[0,.22,.50,.80,1.05,1.30,1.62,2.05,2.6,3.15],[.196,.232,.262,.238,.12,-.055,.055,-.02,-.16,-.17]);d=np.maximum(d,q-y+.004*np.sin(a*90));return d+.0022*np.sin(p[...,0]*210+y*60)*np.sin(p[...,2]*190)
    attacca(F,'capelli',cuf,(-.34,-.22,-.40),(.34,.42,.34),.0075,O,ch,'pelo')
    PV=[(2.05,.17,0),(1.98,.33,0),(1.86,.435,.005),(1.60,.45,.02),(1.30,.44,.04),(.95,.485,.07),(.55,.54,.10),(.12,.60,.13)]
    v,uv=veste(PV,16,seme=314,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ne,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    y=np.linspace(2.0,.20,60);F.add('apertura',tubo(np.stack([.012*np.sin(y*3),y,zq(y)+.030],-1),.013,8),'#4a424e','lino','corpo')
    for r,h,c,k in((.186,2.085,ro,.034),(.160,2.122,'#f6f0e4',.016)):F.add('collo_'+str(k),tubo(np.stack([r*np.sin(u),h+.014*-np.cos(u),.02+r*np.cos(u)],-1),k,10),c,'lino','corpo')
    F.add('cintura',tubo(np.stack([.452*np.sin(u),np.full(100,1.34),.02+.452*.87*np.cos(u)],-1),.020,8),'#1c181f','cuoio','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.345,1.88,0),(s*.53,1.48,.10),(s*.31,1.38,.44),r=(.165,.150,.105),col=ro,mat='velluto',polso=('#f6f0e4','lino'),seme=s+314,manica=1.10,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,machiavelli=machiavelli).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
