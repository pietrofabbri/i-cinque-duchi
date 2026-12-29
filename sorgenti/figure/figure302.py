"""La figura nuova del film prima della tappa 3-2: Niccolò Copernico.
Volto, capelli e veste rossa con i risvolti grigi dal ritratto del municipio di Toruń, dipinto intorno al 1580 da un autoritratto perduto (così dice la tradizione).
python3 figure302.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, copernico nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def copernico():
    F=Fig();O=V(0,2.47,.03);ca='#e6b088';ro='#b5382a';gr='#8d8a90';ne='#2a2430';ch='#2e211c';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'copernico','copernico-torun.jpg',ch,'#4a3a2a',carne=ca,taglio='onde',collo=.06,largo=.118,uniforme=.94,luce=.30)
    def ricci(p):   # due masse di ricci sotto le orecchie, frangia corta sulla fronte
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);w=.013*np.sin(q[...,1]*52+q[...,2]*18)*np.sin(q[...,2]*40+q[...,0]*25)
        d=su(ell(q,(.262,-.115,-.055),(.105,.175,.170)),ell(q,(.10,-.10,-.265),(.20,.20,.10)),.06);d=np.maximum(d,-ell(p,(0,-.02,.06),(.215,.40,.25)));return d+w
    attacca(F,'ricci',ricci,(-.42,-.34,-.42),(.42,.12,.18),.0095,O,ch,'pelo')
    def frangia(p):
        a=np.arctan2(p[...,0],p[...,2]);d=np.abs(ell(p,(0,.052,-.045),(.276,.300,.320)))-.021;d=np.maximum(d,np.abs(a)-1.0);y=.178-.050*np.abs(np.sin(a*7+.6))-.03*np.abs(a);d=np.maximum(d,y-p[...,1]);d=np.maximum(d,-p[...,2]);return d
    attacca(F,'frangia',frangia,(-.34,.05,.0),(.34,.40,.34),.0085,O,ch,'pelo')
    PV=[(2.05,.17,0),(1.98,.32,0),(1.86,.43,.005),(1.60,.455,.02),(1.30,.46,.04),(.95,.50,.06),(.55,.55,.08),(.20,.59,.10)]
    v,uv=veste(PV,15,seme=302,sz=.88,nv=140,nu=320,prof_p=.08);F.add('veste',v,ro,'velluto','corpo',uv)
    # davanti nero e colletto bianco, risvolti di pelliccia grigia
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.89
    y=np.linspace(2.02,.26,70);lar=np.interp(y,[.26,1.3,1.9,2.02],[.075,.07,.115,.13]);z=zq(y)+.040;q=np.stack([np.stack([s*lar,y,z-.03*abs(s)],-1) for s in np.linspace(-1,1,7)],1);vv,tt=griglia(q,False);n_=normali(vv,tt);tt=tt if n_[:,2].mean()>0 else tt[:,::-1];F.add('davanti',(vv,tt),ne,'lino','corpo')
    for s in(-1,1):
        P=np.stack([s*(lar+.045),y,z+.008],-1);F.add('risvolto_'+('s' if s<0 else 'd'),tubo(P,.050+.007*np.sin(np.arange(70)*2.4),12),gr,'pelo','corpo')
    a=np.linspace(.62,2*np.pi-.62,90);F.add('bavero',tubo(np.stack([.235*np.sin(a),2.075+.035*np.cos(a)*-1,.0+.215*np.cos(a)],-1),.062+.007*np.sin(np.arange(90)*2.3),12),gr,'pelo','corpo')
    F.add('camicia',tubo(np.stack([.158*np.sin(u),2.115+.012*np.cos(u),.025+.158*np.cos(u)],-1),.030,10),'#f3ece0','lino','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.345,1.88,0),(s*.53,1.48,.10),(s*.31,1.38,.44),r=(.150,.135,.105),col=ro,mat='velluto',polso=(gr,'pelo'),seme=s+302,manica=1.12,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#2a2226');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,copernico=copernico).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
