"""Le figure nuove del film prima della tappa 3-30: Isabella d'Este da grande, marchesa di Mantova. Con Ercole II del film 11.
Volto, balzo (il copricapo a ciambella), riccioli rossi, veste nera, maniche verdi ricamate e pelliccia bianca dal ritratto di Tiziano, circa 1535 (Kunsthistorisches Museum, Vienna). Aveva piu' di sessant'anni: Tiziano la dipinse giovane.
python3 figure330.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, isabella, ercole nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def isabella():
    F=Fig();O=V(0,2.42,.03);cp='#b5652f';ne='#26222c';ve='#2f5f5c';bi='#f4efe4';ca='#f0c6aa';oro='#c99a45';u=np.linspace(0,2*np.pi,120)
    testa_vera(F,tuple(O),'isabellam','isabella-tiziano.jpg',cp,'#6a6a58',carne=ca,taglio='niente',collo=.05,largo=.110,uniforme=.8,luce=.65,occhi_=1.08)
    def chi(p):   # riccioli rossi intorno alla fronte e sul collo
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);d=ell(p,(0,.050,-.050),(.305,.305,.320));vi=np.maximum((np.sqrt((ax/.205)**2+((y+.03)/.230)**2)-1)*.2,-(p[...,2]-.03));vi=np.where(y<-.03,np.maximum(ax-.205,-(p[...,2]-.03)),vi);d=ss(d,vi,.02);d=np.maximum(d,-.20-y);d=np.maximum(d,-ell(p,(0,.035,-.045),(.235,.240,.245)));return d+.014*np.sin(a*24+y*8)*np.cos(y*42)+.004*np.sin(a*70)
    attacca(F,'capelli',chi,(-.38,-.30,-.42),(.38,.40,.34),.0090,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.044,.092,.256),(s*.138,.102,.212),.009,.004),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#8a5a34','pelo')
    # il balzo: una ciambella grande, a spicchi d'oro e scuri, con il gioiello davanti
    R=.245;r=.150;C=O+V(0,.285,-.085)
    for q in range(5):
        L=[];t0=-.9+q*.62
        for k in range(26):
            a=2*np.pi*(k+.5*(q%2))/26;c=V((R+r*np.cos(t0))*np.sin(a)*1.06,r*1.0*np.sin(t0)-.055*np.cos(a),(R+r*np.cos(t0))*np.cos(a));L.append(palla(tuple(C+c),.056,10,(1,1,1)))
        F.add('balzo%d'%q,unisci(*L),['#c9a25a','#5a4438','#d9b878','#4a3a34','#cfa860'][q],'velluto','testa')
    v,t=palla(tuple(C),.30,24,(1.02,.42,1.0));F.add('balzo_c',(v,t),'#3a2c2a','velluto','testa')
    g=C+V(0,-.03,R+r+.03);F.add('gioiello',unisci(palla(tuple(g),.052,14,(1,1,.5)),*[palla(tuple(g+V(.062*np.sin(x),.062*np.cos(x),0)),.018,8) for x in np.linspace(0,2*np.pi,9)[:-1]]),oro,'oro','testa');F.add('rubino',palla(tuple(g+V(0,0,.022)),.026,12),'#8f1d2a','gemma','testa')
    for s in(-1,1):F.add('orecchino_'+('s' if s<0 else 'd'),palla(tuple(O+V(s*.255,-.13,.03)),.022,10,(1,1.4,1)),bi,'gemma','testa')
    PV=[(2.02,.17,0),(1.94,.31,0),(1.82,.385,.0),(1.64,.375,.0),(1.48,.320,.0),(1.38,.305,.0),(1.28,.37,.05),(1.0,.55,.10),(.55,.70,.13),(.04,.80,.16)]
    v,uv=veste(PV,20,seme=330,nv=150,nu=320,sz=.90);F.add('veste',v,ne,'velluto','corpo',uv)
    # camicia bianca aperta, con l'orlo ricamato
    F.add('petto',mesh(lambda p:np.maximum(ell(p,(0,1.93,.10),(.150,.17,.20)),-(p[...,2]-.03)),(-.19,1.72,.0),(.19,2.12,.34),.0095),ca,'pelle','corpo')
    y=np.linspace(0,1,50)
    for s in(-1,1):
        for q,(c,k) in enumerate(((bi,.040),(oro,.016))):F.add('orlo%d%d'%(s,q),tubo(np.stack([s*(.200-.175*y+.030*q),2.09-.42*y,.10+.245*np.sin(y*1.9+.15)+.02*q],-1),k,10),c,'lino' if q==0 else 'oro','corpo')
    F.add('colletto',tubo(np.stack([.182*np.sin(u),2.075-.02*np.cos(u)+.008*np.sin(u*13),.0+.182*np.cos(u)],-1)[30:91],.040,10),bi,'lino','corpo')
    # la pelliccia bianca con le code nere, su una spalla e giu' davanti
    P=np.array([[.12,2.02,-.22],[.36,2.00,-.06],[.40,1.92,.14],[.28,1.80,.32],[.12,1.62,.40],[-.02,1.46,.38]]);w=np.linspace(0,1,70);K=np.stack([np.interp(w,np.linspace(0,1,6),P[:,i]) for i in range(3)],-1);from scipy.ndimage import gaussian_filter1d as gs;K=gs(K,5,axis=0,mode='nearest');F.add('pelliccia',tubo(K,.098+.010*np.sin(np.arange(70)*2.1),14),bi,'pelo','corpo')
    gg=np.random.default_rng(330);L=[]
    for k in range(6,68,5):c=K[k]+V(.03*gg.uniform(-1,1),.085,.055*gg.uniform(.2,1));L.append(palla(tuple(c),.017,8,(1,1.6,1)))
    F.add('codine',unisci(*L),'#1f1a20','pelo','corpo')
    F.add('cintura',tubo(np.stack([.318*np.sin(u),1.365-.03*np.cos(u),.318*.92*np.cos(u)],-1),.022,8),oro,'oro')
    for s in(-1,1):braccio(F,s,(s*.34,1.82,0),(s*.53,1.45,.10),(s*.28,1.29,.42),r=(.140,.150,.105),col=ve,mat='velluto',polso=(bi,'lino'),seme=s+331,manica=1.10,presa=.15,ms=.90,carne=ca)
    scarpe(F,'#2b262e');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;import figure11;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,isabella=isabella,ercole=getattr(figure11,'ercole2',None) or figure11.ercole).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
