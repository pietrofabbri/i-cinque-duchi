"""Le quattro statue della colonna di piazza Ariostea, per il film prima della tappa 1-19. Tutte di pietra, un colore solo.
Papa Alessandro VII: seduto (così lo scrive la pianta di Bolzoni del 1747); volto dal busto di Bernini (1657).
La Libertà: gesso, volto inventato; il berretto sull'asta è quello delle stampe dell'epoca.
Napoleone: volto dalla testa superstite della statua vera, di Giacomo De Maria (1810); veste, asta e globo dalla stampa e dai frammenti.
Ludovico Ariosto: volto dal busto della sua casa a Ferrara; mantello e libro come nella statua del 1833.
python3 figure19.py scrive figure.pkl e volti.png con borso, paggio e le statue nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
PI,PO,GE='#cfc6b4','#bdb3a0','#e9e5dc'   # pietra, pietra in ombra, gesso
def alloro(F,O,col,oro=None):   # corona di foglie, dalla nuca alla fronte
    L=[]
    for s in(-1,1):
        for i in range(11):
            a=s*(np.pi-i*.262);h=.115+.095*(i/10);R=.318
            for d in(-1,1):
                c=V(R*np.sin(a),h+d*.022,R*np.cos(a)-.035);T=V(-s*np.cos(a)*-1,.22,s*np.sin(a)*-1)*1.;T=T/ln(T[None])[0];n=V(np.sin(a),.15,np.cos(a));n/=ln(n[None])[0];b=np.cross(T,n)
                u,w=np.meshgrid(np.linspace(0,1,9),np.linspace(-1,1,5),indexing='ij');lar=.036*np.sin(np.pi*np.clip(u*.95+.03,0,1))**.8;P=c+u[...,None]*.125*T+(w*lar)[...,None]*(b+.25*d*V(0,1,0))+(.018*np.sin(np.pi*u)-.012*w*w)[...,None]*n;v,t=griglia(P,False);L.append(unisci((v,t),(v-n*.006,t[:,::-1])))
    v,t=unisci(*L);F.add('alloro',(v+O,t),oro or col,'oro' if oro else 'lino','testa')
def ciocche(F,O,col):   # capelli corti a ciocche sulla fronte, da busto
    def g(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.075,-.040),(.292,.300,.300));fr=.150+.030*np.cos(a*9+.6)+.05*sm(.5,1.2,np.abs(a))*-1-.30*sm(.9,1.5,np.abs(a));d=np.maximum(d,-(y-fr));d=np.maximum(d,-ell(p,(0,.06,-.045),(.225,.24,.24)));return d+.010*np.sin(a*13+3*np.sin(y*17))*np.sin(y*21+a*2)
    attacca(F,'capelli',g,(-.40,-.28,-.42),(.40,.42,.36),.0095,O,col,'pelo')
def toga(F,col,seme,sotto=PO):
    v,uv=veste([(2.05,.17,0),(1.97,.33,0),(1.84,.43,.01),(1.6,.42,.02),(1.36,.40,.04),(1.08,.45,.06),(.60,.50,.08),(.10,.56,.10)],20,seme=seme,nv=130,nu=320,sz=.84);F.add('veste',v,sotto,'lino','corpo',uv)
    L=[]                    # il mantello che gira da una spalla al fianco opposto, a pieghe
    for k in range(9):
        w=np.linspace(-.25,2*np.pi-.55,90);y=1.93-.05*k-(.62+.022*k)*np.sin(np.clip((w)/2,0,np.pi))**1.6*(1+.0*w);y0=np.interp(y,[.6,1.08,1.36,1.6,1.84,1.97],[.50,.45,.40,.42,.43,.33]);a=-.75+w;R=y0+.030+.012*np.sin(w*5+k);L.append(tubo(np.stack([R*np.sin(a),y,R*.84*np.cos(a)+.02],-1),.034+.006*np.sin(k*2.1),10))
    F.add('mantello',unisci(*L),col,'lino','corpo')
    v,uv=veste([(1.30,.36,-.01),(1.20,.46,.0),(.90,.52,.02),(.55,.56,.04),(.42,.565,.05)],13,seme=seme+1,nv=60,nu=300,sz=.86);q=v[0];a=np.arctan2(q[:,0],q[:,2]);q[:,1]+=.20*np.sin(a+.6);F.add('drappo',unisci((q,v[1]),(q*V(.96,1,.96),v[1][:,::-1])),col,'lino','corpo')
def statua(F,O,nome,foto,cp,ca,**k):testa_vera(F,tuple(O),nome,foto,cp,'#8d8474',carne=ca,uniforme=.86,luce=.55,**k)
def napoleone():
    F=Fig();O=V(0,2.47,.03);statua(F,O,'napoleone','napoleone-demaria.jpg',PI,PI,taglio='niente',collo=.07,largo=.128);ciocche(F,O,PO);alloro(F,O,PO,'#c79a48')
    toga(F,PI,194);scarpe(F,PO)
    braccio(F,-1,(-.36,1.90,0),(-.60,1.72,.10),(-.66,2.06,.30),r=(.140,.115,.075),col=PI,mat='lino',seme=195,manica=.95,presa=.85,ms=1.05,carne=PI)
    braccio(F,1,(.36,1.90,0),(.54,1.50,.08),(.42,1.42,.44),r=(.140,.120,.075),col=PI,mat='lino',seme=196,manica=.95,presa=.35,ms=1.05,carne=PI)
    F.add('asta',tubo(np.stack([np.full(12,-.655),np.linspace(.92,2.86,12),np.full(12,.37)],-1),.026,12),PO,'lino','braccio_s');F.add('palla',palla((-.655,2.90,.37),.062,16),'#c79a48','oro','braccio_s');F.add('globo',palla((.42,1.52,.52),.115,24),'#c79a48','oro','braccio_d');return F
def papa7():
    F=Fig();O=V(0,2.45,.03);statua(F,O,'papa7','alessandro7-bernini.jpg',PI,PI,taglio='niente',collo=.06,largo=.118);ciocche(F,O,PO)
    attacca(F,'camauro',lambda p:np.maximum(ss(ell(p,(0,.13,-.05),(.312,.285,.318)),ell(p,(0,.10,-.05),(.285,.262,.290)),.01),-(p[...,1]-.16+.24*sm(.05,-.15,p[...,2]))),(-.40,-.12,-.42),(.40,.46,.36),.0095,O,PI,'lino')
    attacca(F,'pizzo',lambda p:np.minimum(cap(p,(0,-.215,.245),(0,-.345,.225),.042,.012),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.012,-.100,.290),(.105,-.080,.245),.016,.007))+.003*np.sin(p[...,0]*180),(-.16,-.42,.10),(.16,-.03,.36),.006,O,PI,'pelo')
    v,uv=veste([(2.05,.17,0),(1.97,.33,0),(1.84,.44,.01),(1.6,.46,.02),(1.36,.47,.02),(1.22,.50,.02)],12,seme=197,nv=80,nu=300,sz=.86);F.add('mozzetta',v,PI,'lino','corpo',uv)
    def grembo(p):
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);d=su(cap(q,(.20,1.10,-.05),(.25,1.06,.58),.25,.20),cap(q,(.25,1.02,.58),(.27,.14,.66),.20,.23),.10);d=su(d,ell(p,(0,.60,.40),(.34,.62,.30)),.12);return d+.016*np.sin(p[...,0]*34+3*np.sin(p[...,1]*5))*sm(1.2,.8,p[...,1])
    F.add('grembo',mesh(grembo,(-.62,-.02,-.34),(.62,1.42,1.0),.016),PI,'lino','corpo')
    bx=lambda p,c,r:np.max(np.abs(p-V(*c))-V(*r),-1);F.add('trono',mesh(lambda p:np.minimum(np.minimum(bx(p,(0,.45,-.10),(.62,.45,.36)),bx(p,(0,1.35,-.44),(.56,1.0,.07))),np.minimum(bx(p,(-.60,1.05,.0),(.07,.09,.36)),bx(p,(.60,1.05,.0),(.07,.09,.36)))),(-.74,-.04,-.56),(.74,2.42,.42),.022),PO,'lino','corpo')
    w=np.linspace(-1,1,40);F.add('stola',unisci(*[tubo(np.stack([s*(.13+.06*np.linspace(0,1,30)),np.linspace(1.98,1.24,30),np.interp(np.linspace(1.98,1.24,30),[1.24,1.6,1.84,1.98],[.47,.44,.40,.30])],-1),.035,8) for s in(-1,1)]),PO,'lino','corpo')
    braccio(F,-1,(-.36,1.90,0),(-.58,1.60,.16),(-.46,1.92,.48),r=(.150,.130,.080),col=PI,mat='lino',seme=198,manica=1.1,presa=.25,ms=1.0,carne=PI);braccio(F,1,(.36,1.90,0),(.60,1.48,.06),(.56,1.24,.36),r=(.150,.130,.080),col=PI,mat='lino',seme=199,manica=1.1,presa=.5,ms=1.0,carne=PI);return F
def liberta():
    F=Fig();O=V(0,2.45,.03);statua(F,O,'beatrice','beatrice-bartolomeo.jpg',GE,GE,taglio='onde',collo=.05,largo=.106,naso=.9)
    v,uv=veste([(2.04,.15,0),(1.95,.30,0),(1.82,.39,.02),(1.62,.37,.05),(1.46,.30,.02),(1.36,.32,.02),(1.05,.42,.04),(.6,.48,.06),(.10,.56,.08)],24,seme=200,nv=130,nu=320,sz=.84);F.add('veste',v,GE,'lino','corpo',uv);u=np.linspace(0,2*np.pi,90);F.add('cintura',tubo(np.stack([.325*np.sin(u),1.45+0*u,.02+.325*.84*np.cos(u)],-1),.022,8),'#d6d0c2','lino','corpo');scarpe(F,GE)
    braccio(F,-1,(-.33,1.88,0),(-.56,1.72,.10),(-.62,2.04,.30),r=(.110,.092,.066),col=GE,mat='lino',seme=201,manica=1.0,presa=.85,ms=.95,carne=GE);braccio(F,1,(.33,1.88,0),(.50,1.50,.08),(.36,1.42,.42),r=(.110,.095,.066),col=GE,mat='lino',seme=202,manica=1.0,presa=.3,ms=.95,carne=GE)
    F.add('asta',tubo(np.stack([np.full(12,-.615),np.linspace(.60,2.82,12),np.full(12,.37)],-1),.024,12),'#d6d0c2','lino','braccio_s');F.add('berretto',mesh(lambda p:su(ell(p,(-.615,2.86,.37),(.125,.10,.125)),ell(p,(-.615,2.97,.45),(.075,.075,.09)),.07),(-.80,2.72,.18),(-.42,3.10,.60),.010),GE,'lino','braccio_s')
    F.add('tavola',mesh(lambda p:np.max(np.abs(p-V(.36,1.50,.50))-V(.17,.24,.022),-1),(.14,1.22,.44),(.58,1.78,.56),.010),GE,'lino','braccio_d');return F
def ariosto():
    F=Fig();O=V(0,2.47,.03);statua(F,O,'ariosto','ariosto-busto-casa.jpg',PI,PI,taglio='corto',collo=.07,largo=.122,simm=.9);barba(F,O,PO,giu=.36,largo=.205);alloro(F,O,PO)
    toga(F,PI,203,PI);scarpe(F,PO)
    braccio(F,-1,(-.36,1.90,0),(-.56,1.52,.12),(-.12,1.64,.46),r=(.145,.125,.078),col=PI,mat='lino',seme=204,manica=1.05,presa=.15,ms=1.0,carne=PI);braccio(F,1,(.36,1.90,0),(.56,1.46,.08),(.40,1.24,.42),r=(.145,.125,.078),col=PI,mat='lino',seme=205,manica=1.05,presa=.6,ms=1.0,carne=PI)
    F.add('libro',mesh(lambda p:np.max(np.abs(p-V(.38,1.20,.54))-V(.13,.18,.045),-1),(.20,.98,.46),(.56,1.42,.62),.009),PO,'cuoio','braccio_d');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,napoleone=napoleone,papa7=papa7,liberta=liberta,ariosto=ariosto).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
