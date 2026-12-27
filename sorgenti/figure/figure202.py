"""La figura nuova del film prima della tappa 2-2: Pitagora. E la funzione antico(), per tutti i personaggi in tunica e mantello del secondo anno.
Pitagora: nessun ritratto dal vero. Volto dal busto romano dei Musei Capitolini, che lo immagina con un panno avvolto in testa e la barba lunga. Colori immaginati.
python3 figure202.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, pitagora nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca,pelo_
from figure23 import barba
u=np.linspace(0,2*np.pi,100)
PR=[(2.05,.15,0),(1.98,.28,0),(1.86,.385,.01),(1.62,.40,.03),(1.36,.385,.05),(1.08,.44,.08),(.62,.50,.11),(.22,.545,.14)]
def antico(F,ca,tun,man,orlo=None,seme=202,mani=(.25,.25),sc='#6a4a30',toga=False):
    """tunica fino alle caviglie e mantello di traverso: dalla spalla sinistra di chi guarda al fianco destro, con le pieghe"""
    v,uv=veste(PR,15,seme=seme,sz=.86,nv=130,nu=300,prof_p=.07);F.add('tunica',v,tun,'lino','corpo',uv);R=lambda y:np.interp(y,[p[0] for p in PR][::-1],[p[1] for p in PR][::-1])
    # il mantello: stessa sagoma, un po' piu' larga, tagliata da un piano obliquo
    v2,uv2=veste([(y,r+.040+.012*(y<1.4),q+.02) for y,r,q in PR],13,seme=seme+7,sz=.87,nv=130,nu=300,prof_p=.09);vv,tt=v2;c=vv[tt].mean(1);su_=c[:,1]<1.52+1.15*c[:,0]*np.where(c[:,2]>0,1,.75)+.0;giu=c[:,1]>.46-.30*c[:,0];k=su_&giu&(c[:,1]<2.02);F.add('mantello',(vv,tt[k]),man,'velluto' if toga else 'lino','corpo',uv2)
    L=[]
    for i in range(5):   # rotolo di pieghe lungo il taglio
        t=np.linspace(0,1,70);x=mix_(-.40,.33,t);y=1.52+1.15*x+.030*(i-2)+.012*np.sin(t*9+i*2);r=R(y)+.055+.012*np.sin(i*2.3);x=np.clip(x,-r*.96,r*.96);L.append(tubo(np.stack([x,y,np.sqrt(np.maximum(.002,r**2-x**2))*.88+.02+.010*np.cos(i*1.7)],-1),.026,8))
        x=mix_(.33,-.40,t);y=1.60+.95*x+.030*(i-2);r=R(y)+.052;x=np.clip(x,-r*.96,r*.96);L.append(tubo(np.stack([x,y,-np.sqrt(np.maximum(.002,r**2-x**2))*.88-.0],-1),.026,8))
    F.add('pieghe',unisci(*L),man,'velluto' if toga else 'lino','corpo');F.add('spalla_m',mesh(lambda p:ell(p,(.335,1.90,.0),(.150,.135,.190))+.012*np.sin(p[...,2]*46+p[...,1]*12),(.10,1.70,-.25),(.54,2.09,.25),.011),man,'velluto' if toga else 'lino','corpo')
    if orlo:
        t=np.linspace(0,1,70);x=mix_(-.40,.33,t);y=1.445+1.15*x;r=R(y)+.075;x=np.clip(x,-r*.96,r*.96);F.add('orlo_m',tubo(np.stack([x,y,np.sqrt(np.maximum(.002,r**2-x**2))*.88+.03],-1),.022,8),orlo,'lino','corpo')
    F.add('scollo',tubo(np.stack([.155*np.sin(u),2.04+.014*np.cos(u),.02+.150*np.cos(u)],-1),.024,8),tun,'lino')
    for s,p in zip((-1,1),mani):braccio(F,s,(s*.345,1.90,0),(s*.52,1.50,.10),(s*.32,1.40,.43),r=(.145,.130,.085),col=man if s>0 else tun,mat='lino',polso=(tun,'lino'),seme=s+seme,manica=1.15,presa=p,ms=1.0,carne=ca)
    scarpe(F,sc);return F
mix_=lambda a,b,t:a+(b-a)*t
def pitagora():
    F=Fig();O=V(0,2.47,.03);ca='#d2a07a';cp='#c9c0b0';pa='#e6dcc4'
    testa_vera(F,tuple(O),'pitagora','pitagora-busto-foro.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.97,luce=.35);barba(F,O,cp,giu=.56,largo=.185)
    def panno(p):   # il panno avvolto attorno alla testa, con le pieghe in tondo
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-.05*p[...,0];q=np.stack([p[...,0],y,p[...,2]],-1);d=su(ell(q,(0,.245,-.045),(.335,.135,.345)),ell(q,(0,.31,-.06),(.270,.135,.285)),.05);d=np.maximum(d,.140-.0*a-y+.03*np.cos(a));d=np.maximum(d,-ell(p,(0,.06,-.045),(.270,.24,.275)));return d+.011*np.sin(y*64+a*1.5+.8*np.sin(a*2))
    attacca(F,'panno',panno,(-.42,.06,-.46),(.42,.50,.38),.0095,O,pa,'lino')
    return antico(F,ca,'#f2ead8','#5f86a0',orlo='#e8c46a',seme=202,mani=(.25,.5))
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,pitagora=pitagora).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
