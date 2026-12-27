"""Le figure nuove del film prima della tappa 1-11: Ercole II d'Este (1508-1559) e Renata di Francia (1510-1575).
Ercole: ritratto attribuito a Niccolo' dell'Abate, che si pensa lo mostri: berretto nero con piuma e medaglia, barba scura, pelliccia chiara. La medaglia di Pompeo Leoni (1554) conferma barba e ricci.
Renata: disegno francese dal vero, della cerchia di Clouet, con la scritta «Madame de Ferrare». E' un disegno quasi senza colore: l'incarnato e' ricostruito.
python3 figure11.py scrive figure.pkl e volti.png con borso, paggio, ercole, renata nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure8 import pelo_
def attacca(F,nome,g,lo,hi,h,O,col,mat,parte='testa'):v,t=mesh(g,lo,hi,h);F.add(nome,(v+O,t),col,mat,parte)
def ercole():
    F=Fig();O=V(0,2.47,.03);cp='#33271f';ro='#6d1c28';pe='#a59b8c';ne='#22202a';ca='#e0b092'
    testa_vera(F,tuple(O),'ercole2','ercole2-dellabate.jpg',cp,'#4b5548',carne=ca,taglio='corto',collo=.08,largo=.128,uniforme=.5,luce=.6)
    def bb(p):   # barba piena, scura, squadrata
        y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.205,.09),(.205,.150,.180));d=su(d,cap(p,(0,-.25,.17),(0,-.36,.16),.120,.090),.07);d=su(d,cap(q,(.012,-.096,.292),(.110,-.155,.226),.022,.014),.02);d=ss(d,ell(p,(0,-.146,.300),(.055,.015,.07)),.015);d=np.maximum(d,y+.070);d=np.maximum(d,-(p[...,2]-.02)-.1);return d+.006*np.sin(p[...,0]*95+4*np.sin(y*21))+.003*np.sin(p[...,0]*210+y*37)
    attacca(F,'barba',bb,(-.30,-.52,-.12),(.30,-.05,.40),.0092,O,'#3a2a20','pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.042,.082,.268),(s*.150,.094,.218),.013,.006)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.05,.18),(max(s*.02,s*.18),.13,.31),.005,O,'#33251c','pelo')
    # berretto nero, largo e piatto, inclinato: piuma, medaglia d'oro, perline
    def ber(p):
        y=p[...,1]-.10*p[...,0];d=ell(np.stack([p[...,0],y,p[...,2]],-1),(-.03,.285,-.03),(.40,.105,.385));d=su(d,ell(np.stack([p[...,0],y,p[...,2]],-1),(0,.225,-.04),(.315,.12,.325)),.04);d=np.maximum(d,.150+.10*p[...,2]-y);d=np.maximum(d,-ell(p,(0,.08,-.045),(.285,.24,.285)));return d+.006*np.sin(np.arctan2(p[...,0],p[...,2])*13)*np.clip((y-.2)*8,0,1)
    attacca(F,'berretto',ber,(-.50,.05,-.48),(.46,.46,.42),.0100,O,ne,'velluto')
    pl=[(.20,.30,.24),(.34,.36,.16),(.42,.40,.0),(.42,.36,-.18)];F.add('piuma',pelo_(np.array(pl)+O,.052,3),'#3c3844','pelo','testa')
    F.add('medaglia',palla(tuple(O+V(.17,.235,.268)),.040,14,(1,1,.4)),'#c99a45','oro','testa')
    for k in range(5):
        a=-.9+k*.34;F.add('perla%d'%k,palla(tuple(O+V(.325*np.sin(a),.195+.03*np.sin(a),-.04+.335*np.cos(a))),.014,8),'#efe9dc','osso' if 0 else 'lino','testa')
    u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.185*np.sin(u),2.085+.012*np.sin(u*11),.02+.18*np.cos(u)],-1),.034+.006*np.sin(u*17),12),'#efe7d6','lino','corpo')
    v,uv=veste([(2.05,.18,0),(1.95,.35,0),(1.82,.44,.01),(1.6,.45,.02),(1.38,.415,.03),(1.28,.43,.07),(1.0,.52,.12),(.78,.56,.16)],18,seme=111,nv=130,nu=300,sz=.88);F.add('veste',v,ro,'broccato','corpo',uv)
    F.add('cintura',tubo(np.stack([.430*np.sin(u),1.34-.03*np.cos(u),.430*.9*np.cos(u)],-1),.026,8),'#2a1a16','cuoio')
    # catena d'oro di grani, come nel ritratto
    w=np.linspace(-1,1,25);P=np.stack([w*.25,1.52+.44*np.abs(w)**1.7,.43-.13*w**2],-1);F.add('catena',unisci(*[palla(tuple(p),.024 if i%4==0 else .015,8) for i,p in enumerate(P)]),'#c08a3c','oro','corpo');F.add('pendente',palla((0,1.46,.445),.042,12,(1,1.2,.5)),'#c99a45','oro','corpo')
    for s in(-1,1):
        yy=np.linspace(1.98,.30,54);x=np.linspace(0,1,9);R=np.interp(yy,[.3,.74,1.0,1.28,1.6,1.82,1.98],[.72,.66,.62,.54,.52,.50,.36]);ce=np.interp(yy,[.3,1.3,1.75,1.98],[.27,.25,.24,.17]);la=np.interp(yy,[.3,1.3,1.8,1.98],[.36,.26,.24,.15]);S=np.stack([np.stack([s*np.minimum(c+q*l,r*.98),np.full(9,y),np.sqrt(np.maximum(.004,r*r-np.minimum(c+q*l,r*.98)**2))*.90+.015],-1) if 0 else np.stack([s*np.minimum(c+x*l,r*.98),np.full(9,y),np.sqrt(np.maximum(.004,r*r-np.minimum(c+x*l,r*.98)**2))*.90+.015],-1) for y,r,c,l,q in zip(yy,R,ce,la,yy)]);vv,tt=griglia(S,False);tt=tt if s<0 else tt[:,::-1];k='s' if s<0 else 'd';F.add('banda_'+k,unisci((vv,tt),(vv-V(0,0,.02),tt[:,::-1])),ne,'velluto','corpo');F.add('pelo_'+k,pelo_(np.stack([s*ce,yy,np.sqrt(np.maximum(.004,R**2-ce**2))*.90+.03],-1),.105,s+5),pe,'pelo','corpo')
    w=np.linspace(-2.35,2.35,60);F.add('bavero',pelo_(np.stack([.31*np.sin(w+np.pi),1.985+.05*np.cos(w),-.02+.27*np.cos(w+np.pi)],-1),.112,8),pe,'pelo','corpo')
    v2,uv2=veste([(1.95,.36,0),(1.80,.475,.0),(1.4,.50,.03),(1.0,.60,.07),(.30,.70,.12)],12,seme=112,nv=80,nu=300,sz=.9);n=v2[0];a=np.arctan2(n[:,0],n[:,2]);ok=np.abs(a)>1.0;t=v2[1][ok[v2[1]].all(1)];F.add('dietro',(n,t),ne,'velluto','corpo',uv2)
    for s in(-1,1):braccio(F,s,(s*.38,1.92,0),(s*.57,1.52,.06),(s*.44,1.24,.34),r=(.185,.165,.115),col=ne,mat='velluto',polso=('#efe7d6','lino'),seme=s+131,manica=1.15,presa=.15,ms=1.06,carne=ca)
    for s in(-1,1):
        k='s' if s<0 else 'd';F.add('calza_'+k,tubo([(s*.2,.90,.0),(s*.2,.45,.01),(s*.2,.12,-.01)],np.array([.17,.135,.085]),16),'#2c2630','lino','piede_'+k);F.piv['piede_'+k]=V(s*.2,0,0)
    scarpe(F,'#1f1a1c');return F
def renata():
    F=Fig();O=V(0,2.40,.03);cp='#8a5a34';ab='#6c5a86';gr='#cfc4b4';ca='#f0c9ae'
    testa_vera(F,tuple(O),'renata','renata-clouet.jpg',cp,'#6a6a58',carne=ca,taglio='niente',collo=.05,largo=.112,uniforme=.92,luce=.8,occhi_=1.12)
    def chi(p):   # capelli lisci, divisi in mezzo, sotto la cuffia
        d=ell(p,(0,.045,-.045),(.288,.292,.300));vi=np.maximum(np.abs(p[...,0])-(.205-.62*np.clip(p[...,1]-.10,0,1)-.10*np.clip(.10-p[...,1],0,1)*0),-(p[...,2]-.02));vi=np.maximum(vi,p[...,1]-.245);d=ss(d,vi,.02);d=np.maximum(d,-.19-p[...,1]);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+.0035*np.sin(p[...,0]*150+p[...,1]*40)
    attacca(F,'capelli',chi,(-.36,-.28,-.40),(.36,.38,.34),.0092,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.044,.092,.256),(s*.138,.100,.212),.008,.004),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#8a6644','pelo')
    # cuffia francese: banda bianca, orlo rosso e oro, velo scuro dietro
    a=np.linspace(-1.95,1.95,60)
    def arco(r,z,k):return np.stack([r*np.sin(a),.045+(r+.015)*np.cos(a),z-.13*np.abs(np.sin(a))**2*0+k*np.cos(a)],-1)+O
    F.add('cuffia1',tubo(arco(.300,-.01,.05),.026,10),'#f3ecdf','lino','testa');F.add('cuffia2',tubo(arco(.318,-.045,.05),.032,10),'#b0432c','velluto','testa');F.add('cuffia3',unisci(*[palla(tuple(p),.015,7) for p in arco(.348,-.045,.05)[::3]]),'#d9b45a','oro','testa')
    def velo(p):
        y=p[...,1];d=ell(p,(0,.045,-.075),(.325,.330,.310));e=np.sqrt((p[...,0]/1.05)**2+((p[...,2]+.10)/.85)**2)-(.300+.06*np.clip(-y,0,1));e=np.maximum(e,np.maximum(y-.05,-.72-y));d=su(d,e,.03);d=np.maximum(d,p[...,2]+.055);d=np.maximum(d,-np.maximum(ell(p,(0,.0,-.045),(.29,.60,.27)),-.6-y));return d+.008*np.sin(np.arctan2(p[...,0],p[...,2])*16)*np.clip(-y*3,0,1)
    attacca(F,'velo',velo,(-.42,-.78,-.50),(.42,.42,.02),.0105,O,'#3b2b45','lino')
    # camicia bianca fino al collo, abito con scollo quadrato, maniche larghe
    F.add('camicia',mesh(lambda p:np.maximum(ell(p,(0,1.93,.02),(.335,.21,.285)),-(p[...,1]-1.76))+.004*np.sin(np.arctan2(p[...,0],p[...,2])*44),(-.4,1.70,-.33),(.4,2.18,.36),.0100),'#f4eee2','lino','corpo')
    u=np.linspace(0,2*np.pi,100);F.add('filo',unisci(*[palla((.150*np.sin(q),2.075-.018*np.cos(q),.02+.155*np.cos(q)),.014,7) for q in np.linspace(0,2*np.pi,34)[:-1]]),'#efe9dc','lino','corpo')
    v,uv=veste([(1.86,.36,0),(1.78,.385,.0),(1.62,.375,.0),(1.46,.315,.0),(1.36,.300,.0),(1.26,.36,.05),(1.0,.53,.10),(.55,.68,.13),(.04,.78,.16)],20,seme=113,nv=150,nu=320,sz=.90);F.add('veste',v,ab,'velluto','corpo',uv)
    F.add('orlo',tubo(np.stack([.362*np.sin(u),1.865+.0*u,.362*.90*np.cos(u)],-1),.024,10),'#b98a3d','oro','corpo');F.add('cintura',tubo(np.stack([.312*np.sin(u),1.335-.05*np.cos(u),.312*.92*np.cos(u)],-1),.020,8),'#d9b45a','oro')
    F.add('sottana',unisci(*[(lambda S:(griglia(S,False)))(np.stack([np.stack([np.linspace(-1,1,14)*w_,np.full(14,y),np.sqrt(np.maximum(.01,r*r-(np.linspace(-1,1,14)*w_)**2))*.90+.022],-1) for y,r,w_ in zip(np.linspace(1.24,.06,30),np.interp(np.linspace(1.24,.06,30),[.04,.55,1.0,1.26],[.80,.70,.55,.38]),np.linspace(.03,.30,30))]))]),gr,'broccato','corpo')
    for s in(-1,1):braccio(F,s,(s*.33,1.80,0),(s*.50,1.44,.08),(s*.30,1.26,.40),r=(.135,.150,.150),col=ab,mat='velluto',polso=('#f4eee2','lino'),seme=s+141,manica=1.3,presa=.15,ms=.90,carne=ca)
    scarpe(F,'#3b2b45');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole=ercole,renata=renata).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
