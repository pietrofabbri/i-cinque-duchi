"""Le figure nuove del film prima della tappa 1-12: Giovanni Romei, mercante, e una monaca del Corpus Domini.
Di Romei non ho trovato ritratti: il volto e' immaginato, preso da un cortigiano dell'affresco di marzo e invecchiato. La monaca e' un personaggio inventato: porta l'abito grigio delle clarisse.
python3 figure12.py scrive figure.pkl e volti.png con borso, paggio, romei, monaca nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure8 import pelo_
from figure11 import attacca
def romei():
    F=Fig();O=V(0,2.45,.03);cp='#a89c8a';bl='#2b4a6e';pe='#6b4a30';ca='#dfae8c'
    testa_vera(F,tuple(O),'c1','schifanoia-marzo.jpg',cp,'#4a3a28',carne=ca,taglio='niente',collo=.08,largo=.138,uniforme=.6,luce=.7)
    def cap_(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=np.maximum(np.sqrt(p[...,0]**2+((p[...,2]+.045)/1.02)**2)-.312-.012*np.sin(a*3+y*9),np.maximum(-.17-.02*np.sin(a*9)-y,y-.16));ap=np.maximum(np.abs(p[...,0])-.262,-(p[...,2]-.02));d=ss(d,ap,.02);d=np.maximum(d,-ell(p,(0,.0,-.045),(.262,.40,.262)));return d+.005*np.sin(a*36+3*np.sin(y*12))+.003*np.sin(a*71)
    attacca(F,'capelli',cap_,(-.42,-.28,-.42),(.42,.24,.36),.0095,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.042,.080,.270),(s*.152,.092,.220),.016,.008)+.0025*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.17),(max(s*.02,s*.18),.13,.31),.005,O,'#8a7c6a','pelo')
    # berretto tondo da mercante, con il rotolo e la falda che scende sulla spalla
    u=np.linspace(0,2*np.pi,110);F.add('rotolo',tubo(np.stack([.300*np.sin(u),O[1]+.205+.022*np.cos(u),O[2]-.045+.312*np.cos(u)],-1),.072+.007*np.sin(u*14),14),'#7a1f2c','velluto','testa')
    attacca(F,'cima',lambda p:np.maximum(ell(p,(-.02,.27,-.06),(.265,.165,.265)),.2-p[...,1])+.007*np.sin(np.arctan2(p[...,0],p[...,2])*12),(-.34,.18,-.40),(.34,.48,.26),.0100,O,'#8c2635','velluto')
    P=np.array([(-.20,2.72,-.12),(-.36,2.62,-.12),(-.40,2.38,-.08),(-.38,2.10,.06),(-.33,1.80,.30),(-.30,1.52,.42)]);F.add('falda',tubo(P,[.05,.085,.075,.07,.07,.055],12),'#8c2635','velluto','testa')
    v,uv=veste([(2.07,.17,0),(1.97,.33,0),(1.85,.445,.01),(1.6,.465,.04),(1.36,.44,.07),(1.26,.45,.09),(1.0,.52,.13),(.5,.60,.17),(.07,.65,.19)],16,seme=121,nv=140,nu=300,sz=.88);F.add('veste',v,bl,'velluto','corpo',uv)
    F.add('collo',pelo_(np.stack([.215*np.sin(u),2.055+0*u,.01+.20*np.cos(u)],-1),.062,4),pe,'pelo','corpo');F.add('cintura',tubo(np.stack([.455*np.sin(u),1.34-.03*np.cos(u),.455*.89*np.cos(u)],-1),.030,8),'#4a2a18','cuoio')
    F.add('borsa',ell_mesh((.27,1.15,.40),(.10,.13,.06)),'#8a5a30','cuoio');F.add('orlo',pelo_(np.stack([.655*np.sin(u),.10+0*u,.655*.88*np.cos(u)],-1),.055,9),pe,'pelo')
    for s in(-1,1):braccio(F,s,(s*.36,1.92,0),(s*.54,1.50,.08),(s*.38,1.28,.38),r=(.165,.16,.14),col=bl,mat='velluto',polso=(pe,'pelo'),seme=s+151,manica=1.35,presa=.2,ms=1.04,carne=ca)
    scarpe(F,'#2a1d18');return F
def ell_mesh(c,r):return mesh(lambda p:ell(p,c,r),V(*c)-V(*r)-.02,V(*c)+V(*r)+.02,.0095)
def monaca(viso='giov',foto='schifanoia-aprile-dettaglio-960.jpg',gr='#8b8680',ca='#eec4a8',naso=0):
    F=Fig();O=V(0,2.36,.03);bi='#f3efe4';ne='#2a272c'
    testa_vera(F,tuple(O),viso,foto,'#6b4a30','#5a4632',carne=ca,taglio='niente',collo=.045,largo=.108,occhi_=1.14,uniforme=.92,luce=.85,naso=naso)
    def soggolo(p):   # tela bianca attorno al viso, giu' fino al petto
        d=ell(p,(0,.02,-.03),(.292,.310,.300));vi=ell(p,(0,.018,.26),(.196,.222,.26));d=ss(d,vi,.02);d=np.maximum(d,-ell(p,(0,.03,-.045),(.250,.265,.250)));g=np.maximum(ell(p,(0,-.30,.02),(.335,.17,.29)),-ell(p,(0,-.12,0),(.16,.20,.16)));return su(d,g,.05)+.004*np.sin(np.arctan2(p[...,0],p[...,2])*22)*np.clip(-(p[...,1]+.18)*8,0,1)
    attacca(F,'soggolo',soggolo,(-.38,-.50,-.36),(.38,.36,.33),.0095,O,bi,'lino')
    def velo(p):
        y=p[...,1];a=np.arctan2(p[...,0],p[...,2]);d=ell(p,(0,.045,-.06),(.325,.335,.325));e=np.sqrt((p[...,0]/1.08)**2+((p[...,2]+.06)/.98)**2)-(.318+.22*np.clip(-y-.05,0,1));e=np.maximum(e,np.maximum(y-.06,-.80-y));d=su(d,e,.04);d=np.maximum(d,p[...,2]-(.02+.13*np.clip(y,0,1)*2));d=np.maximum(d,-np.maximum(ell(p,(0,.02,-.045),(.295,.312,.30)),-9));d=np.maximum(d,-np.maximum(np.sqrt(p[...,0]**2+(p[...,2]+.045)**2)-(.300+.20*np.clip(-y-.05,0,1)),y));return d+.009*np.sin(a*14)*np.clip(-y*3,0,1)
    attacca(F,'velo',velo,(-.56,-.84,-.62),(.56,.42,.20),.0110,O,ne,'lino')
    v,uv=veste([(2.00,.17,0),(1.90,.32,0),(1.78,.40,.01),(1.55,.41,.03),(1.33,.39,.06),(1.05,.46,.10),(.55,.56,.15),(.05,.64,.18)],15,seme=122,nv=140,nu=300,sz=.88);F.add('veste',v,gr,'lino','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('cordone',unisci(tubo(np.stack([.402*np.sin(u),1.33-.03*np.cos(u),.402*.9*np.cos(u)],-1),.024,8),*[palla((.11,1.30-.02*k,.388+.0040*k),.020,8) for k in range(30)],*[palla((.12-.003*k,1.0-.11*k,.432+.02*k),.032,9) for k in range(3)]),'#e8dcc0','lino')
    for s in(-1,1):braccio(F,s,(s*.33,1.84,0),(s*.49,1.46,.08),(s*.32,1.24,.38),r=(.145,.155,.150),col=gr,mat='lino',seme=s+161,manica=1.4,presa=.2,ms=.92,carne=ca)
    scarpe(F,'#4a3a30');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,romei=romei,monaca=monaca).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
