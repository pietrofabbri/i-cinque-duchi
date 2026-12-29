"""La figura nuova del film prima della tappa 3-22: Giovanni Boccaccio.
Volto, cappuccio rosso coi lembi sulle spalle, veste bianca e celeste, collo e sottomaniche rossi dall'affresco di Andrea del Castagno, dipinto circa 75 anni dopo la sua morte (Uffizi).
python3 figure322.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, boccaccio nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def boccaccio():
    F=Fig();O=V(0,2.47,.03);ca='#d39a68';ro='#a8302a';ce='#b9cfea';bi='#f2eee2';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'boccaccio','boccaccio-andrea-del-castagno.jpg','#5a3f2c','#3a2a20',carne=ca,taglio='niente',collo=.055,largo=.122,uniforme=.85,luce=.55)
    def cappuccio(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.075,-.055),(.318,.325,.335));c=np.sqrt(p[...,0]**2+((p[...,2]+.055)/1.0)**2)-(.300-.02*sm(-.10,-.34,y));d=np.where(y<.05,c,d);d=np.maximum(d,-.40-y)-.006*np.sin(a*14)*sm(.10,-.15,y)
        d=np.maximum(d,-(np.where(y<.02,np.sqrt(p[...,0]**2+(p[...,2]+.05)**2)-.264,ell(p,(0,.045,-.045),(.262,.268,.268)))));vi=np.maximum(np.abs(p[...,0])-.232,-(p[...,2]-.02));vi=np.maximum(vi,y-(.200-.10*(p[...,0]/.2)**2));return ss(d,vi,.02)
    attacca(F,'cappuccio',cappuccio,(-.40,-.44,-.46),(.40,.46,.36),.0092,O,ro,'velluto')
    PV=[(2.05,.17,0),(1.98,.33,0),(1.86,.44,.005),(1.60,.47,.02),(1.30,.49,.04),(.95,.53,.08),(.55,.59,.12),(.12,.66,.16)]
    v,uv=veste(PV,18,seme=322,sz=.87,nv=140,nu=320,prof_p=.12);F.add('veste',v,ce,'velluto','corpo',uv)
    def rq(y,k):return np.interp(y,[p[0] for p in PV][::-1],[p[k] for p in PV][::-1])
    y=np.linspace(1.93,.18,70)   # le strisce bianche che scendono con le pieghe
    for i in range(18):
        a=2*np.pi*(i+.5)/18+.02*np.sin(y*2+i);r=rq(y,1)+.012;F.add(f'riga{i}',tubo(np.stack([r*np.sin(a),y,.87*r*np.cos(a)],-1),.034*np.interp(y,[.18,1.0,1.93],[1.5,1.1,.6]).mean(),8),bi,'lino','corpo')
    F.add('collo',tubo(np.stack([.182*np.sin(u),2.085+.014*-np.cos(u),.02+.180*np.cos(u)],-1),.034,10),ro,'lino','corpo')
    for s,p in zip((-1,1),(.25,.5)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.31,1.38,.44),r=(.170,.175,.150),col=ce,mat='velluto',polso=(ro,'lino'),seme=s+322,manica=1.10,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#a8302a');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,boccaccio=boccaccio).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
