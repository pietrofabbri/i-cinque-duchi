"""La figura nuova del film prima della tappa 1-13: Lucrezia Borgia (1480-1519).
Volto, capelli raccolti, mantellina nera, colletto e pettorina bianchi vengono dal ritratto della National Gallery of Victoria di Melbourne, attribuito a Dosso Dossi, verso il 1518. Gli studiosi discutono ancora se sia lei.
python3 figure13.py scrive figure.pkl e volti.png con borso, paggio, lucrezia nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def lucrezia():
    F=Fig();O=V(0,2.40,.03);cp='#8c4a26';ne='#2b262e';gr='#5d5868';bi='#f1ebdf';ca='#e9bfa2'
    testa_vera(F,tuple(O),'lucrezia','lucrezia-dossi.jpg',cp,'#5a4a3a',carne=ca,taglio='niente',collo=.05,largo=.112,uniforme=.75,luce=.75,occhi_=1.08)
    def chi(p):   # capelli ramati, riga in mezzo, tirati dietro le orecchie, raccolti sulla nuca
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);d=ell(p,(0,.060,-.045),(.300,.318,.322));d=su(d,ell(p,(0,-.09,-.27),(.165,.165,.13)),.06);vi=np.maximum((np.sqrt((ax/.212)**2+((y+.05)/.245)**2)-1)*.2,-(p[...,2]-.03));vi=np.where(y<-.05,np.maximum(ax-.212,-(p[...,2]-.03)),vi);d=ss(d,vi,.02);d=np.maximum(d,-.17-y);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));d=d+.012*np.exp(-(ax/.012)**2)*(y>.1);return d+.004*np.sin(a*46+y*30)+.003*np.sin(a*90)
    attacca(F,'capelli',chi,(-.36,-.30,-.46),(.36,.40,.34),.0088,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.044,.092,.256),(s*.138,.102,.212),.009,.004),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#7a4426','pelo')
    u=np.linspace(0,2*np.pi,110);F.add('colletto',tubo(np.stack([.172*np.sin(u),2.055+.010*np.sin(u*9),.02+.172*np.cos(u)],-1),.034+.004*np.sin(u*21),12),bi,'lino','corpo')
    F.add('pettorina',mesh(lambda p:np.maximum(ell(p,(0,1.84,.19),(.115,.24,.20)),-(p[...,2]-.18))+.005*np.sin(p[...,0]*120),(-.16,1.55,.1),(.16,2.10,.46),.0095),bi,'lino','corpo')
    v,uv=veste([(2.00,.17,0),(1.92,.31,0),(1.80,.385,.0),(1.62,.375,.0),(1.46,.315,.0),(1.36,.300,.0),(1.26,.36,.05),(1.0,.53,.10),(.55,.68,.13),(.04,.78,.16)],20,seme=131,nv=150,nu=320,sz=.90);F.add('veste',v,gr,'velluto','corpo',uv)
    # mantellina nera aperta davanti
    v2,uv2=veste([(2.03,.20,.0),(1.95,.36,.0),(1.80,.475,.015),(1.55,.53,.04),(1.30,.56,.06),(1.12,.575,.07)],12,seme=132,nv=90,nu=320,sz=.90);q=v2[0];a=np.arctan2(q[:,0],q[:,2]);ok=np.abs(a)>np.interp(q[:,1],[1.1,1.5,1.85,2.03],[.72,.52,.34,.12]);t=v2[1][ok[v2[1]].all(1)];F.add('mantellina',unisci((q,t),(q*V(.97,1,.97),t[:,::-1])),ne,'velluto','corpo')
    F.add('cintura',tubo(np.stack([.312*np.sin(u),1.335-.05*np.cos(u),.312*.92*np.cos(u)],-1),.020,8),'#c99a45','oro');F.add('spilla',palla((0,2.03,.205),.026,10),'#c99a45','oro','corpo')
    for s in(-1,1):braccio(F,s,(s*.34,1.80,0),(s*.52,1.44,.10),(s*.28,1.28,.42),r=(.125,.140,.110),col=ne,mat='velluto',polso=(bi,'lino'),seme=s+171,manica=1.15,presa=.15,ms=.90,carne=ca)
    scarpe(F,'#2b262e');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,lucrezia=lucrezia).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
