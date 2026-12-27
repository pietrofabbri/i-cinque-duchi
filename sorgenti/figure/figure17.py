"""La figura nuova del film prima della tappa 1-17: Marfisa d'Este (verso il 1554 - 1608).
Volto, capelli rossi raccolti in alto, colletto di pizzo aperto, veste nera con le borchie, maniche a rete dorata, collana e catena in vita vengono dal ritratto di Palazzo Ducale a Mantova, dipinto verso il 1580. Che sia lei non e' sicuro: qualcuno ci vede Luisa di Lorena.
python3 figure17.py scrive figure.pkl e volti.png con borso, paggio, marfisa nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def marfisa():
    F=Fig();O=V(0,2.42,.03);cp='#a8481f';ne='#26222b';bi='#f5efe2';ca='#eec3a6';oro='#c99a45'
    testa_vera(F,tuple(O),'marfisa','marfisa-mantova.jpg',cp,'#5a4a34',carne=ca,taglio='niente',collo=.05,largo=.112,uniforme=.8,luce=.7,occhi_=1.08)
    def chi(p):   # capelli rossi crespi, tirati su, alti sulla fronte
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);d=ell(p,(0,.075,-.055),(.300,.325,.315));d=su(d,ell(p,(0,.255,-.03),(.235,.150,.235)),.05)
        for s in(-1,1):d=su(d,ell(p,(s*.185,.225,.03),(.125,.125,.150)),.04)
        vi=np.maximum((np.sqrt((ax/.212)**2+((y+.05)/.250)**2)-1)*.2,-(p[...,2]-.03));vi=np.where(y<-.05,np.maximum(ax-.212,-(p[...,2]-.03)),vi);d=ss(d,vi,.02);d=np.maximum(d,-.16-y);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+.009*np.sin(p[...,0]*75+2*np.sin(y*40))*np.sin(y*70+p[...,2]*30)
    attacca(F,'capelli',chi,(-.38,-.30,-.46),(.38,.48,.34),.0088,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.044,.092,.256),(s*.138,.102,.212),.009,.004),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#a05a34','pelo')
    a=np.linspace(-1.25,1.25,15);T=unisci(*[palla((.292*np.sin(x),.285+.035*np.cos(x*1.3),-.0+.262*np.cos(x)),.022,8) for x in a]);F.add('diadema',(T[0]+O,T[1]),bi,'gemma','testa')
    for s in(-1,1):F.add('orecchino_'+('s' if s<0 else 'd'),palla((O[0]+s*.250,O[1]-.175,O[2]+.02),.026,10,(1,1.4,1)),bi,'gemma','testa')
    # colletto alto di pizzo, aperto davanti e alzato dietro la nuca
    nu=150;A=np.linspace(.42,2*np.pi-.42,nu);q=np.linspace(0,1,16)[:,None];al=(.10+.22*sm(.3,1.4,np.minimum(A,2*np.pi-A)))[None];R=.185+.175*q**.9+.010*np.sin(A*34)[None]*q;S=np.stack([R*np.sin(A)[None],2.00+al*q+.008*np.sin(A*34)[None]*q,.0+R*np.cos(A)[None]*.95],-1);vv,tt=griglia(S,False);n_=normali(vv,tt);F.add('pizzo',unisci((vv,tt),(vv-n_*.012,tt[:,::-1])),bi,'lino','corpo');F.add('smerlo',tubo(S[-1],.013,6),'#e6dcc6','lino','corpo')
    F.add('petto',mesh(lambda p:np.maximum(ell(p,(0,1.90,.10),(.17,.19,.22)),-(p[...,2]-.05)),(-.2,1.7,.0),(.2,2.12,.36),.0095),ca,'pelle','corpo')
    v,uv=veste([(1.99,.20,0),(1.92,.33,0),(1.80,.385,.0),(1.62,.365,.0),(1.46,.300,.0),(1.36,.285,.0),(1.26,.36,.05),(1.0,.54,.10),(.55,.69,.13),(.04,.79,.16)],20,seme=171,nv=150,nu=320,sz=.90);F.add('veste',v,ne,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,110);rr=lambda y:np.interp(y,[.55,1.0,1.26,1.36,1.46,1.62,1.80,1.92],[.70,.55,.37,.293,.308,.373,.393,.34])
    bo=[(x,y) for y,L in((1.72,(-.62,.62)),(1.56,(-.45,.45)),(1.44,(0,)),(1.62,(0,)),(1.15,(-.35,.35)),(.92,(-.30,.30)),(.68,(-.27,.27))) for x in L];F.add('borchie',unisci(*[palla((rr(y)*np.sin(x)*1.01,y,rr(y)*np.cos(x)*.905),.026,9,(1,1,.6)) for x,y in bo]),oro,'oro','corpo')
    w=np.linspace(-1.35,1.35,24);F.add('collana',unisci(*[palla((.335*np.sin(x),1.905-.13*np.cos(x)**2,.02+.345*np.cos(x)),.027 if k%2 else .019,9) for k,x in enumerate(w)]),oro,'oro','corpo');F.add('fiore',palla((0,1.70,.375),.040,12,(1,1,.6)),'#d9622a','gemma','corpo')
    F.add('catena',unisci(*[palla((.292*np.sin(x),1.335-.075*np.cos(x),.292*.93*np.cos(x)),.021,8) for x in np.linspace(0,2*np.pi,34)[:-1]],*[palla((.02+.006*np.sin(k),1.24-.052*k,.30+.0170*k),.021,8,(1,1.25,1)) for k in range(13)]),oro,'oro','corpo')
    for s in(-1,1):
        braccio(F,s,(s*.33,1.82,0),(s*.50,1.44,.10),(s*.28,1.28,.42),r=(.125,.125,.080),col='#8a5a34',mat='broccato',polso=(bi,'lino'),seme=s+181,manica=1.1,presa=.25,ms=.88,carne=ca)
        F.add('spallina_'+('s' if s<0 else 'd'),mesh(lambda p:ell(p,(s*.355,1.83,.0),(.135,.11,.15))+.012*np.sin(np.arctan2(p[...,1]-1.83,p[...,2])*7),(s*.355-.17,1.68,-.18),(s*.355+.17,1.98,.18),.011),ne,'velluto','corpo')
    scarpe(F,'#26222b');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,marfisa=marfisa).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
