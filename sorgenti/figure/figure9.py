"""La figura nuova del film prima della tappa 1-9: Antonio Foschini, architetto (1741-1813).
L'unico ritratto trovato e' un tondo di marmo di Gaetano Davia, di profilo, sul palazzo di San Crispino: da li' vengono fronte alta, capelli indietro e lunghi sulla nuca, naso forte. Marmo e di profilo: il colore e il viso di fronte sono presi in prestito da un cortigiano di Schifanoia, invecchiato.
python3 figure9.py scrive figure.pkl e volti.png con borso, paggio, foschini nella cartella corrente. Poi esporta.py."""
import sys,os;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
VISO=os.environ.get('VISO','c3,schifanoia-aprile-palio.jpg').split(',')
def foschini():
    F=Fig();O=V(0,2.47,.03);cp='#a59d92';ab='#2f3a52';bi='#f1ebde'
    testa_vera(F,tuple(O),*VISO,cp,'#4b443a',carne='#dfae8e',taglio='niente',collo=.05,largo=.122,uniforme=.65,luce=.65)
    def chi(p):   # stempiato, capelli all'indietro, onde lunghe sulla nuca
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];on=.016*np.sin(y*30+a*3)*np.clip((.05-y)*8,0,1);d=ell(p,(0,.055,-.055),(.312,.325,.318));d=np.where(y<.06,np.sqrt(p[...,0]**2+((p[...,2]+.055)/1.02)**2)-.310-on,d);d=np.maximum(d,-.33+.20*np.clip((p[...,2]+.10)*4,0,1)-y-.012*np.sin(a*9))
        ap=np.maximum(np.maximum(np.abs(p[...,0])-.238,-(p[...,2]-.0)),y-(.245-1.1*np.clip(np.abs(p[...,0])-.08,0,1)**1.4));ap2=np.maximum(np.maximum(-(p[...,2]-.04),y-.05),-.9);d=ss(ss(d,ap,.02),ap2,.02);return np.maximum(d,-ell(p,(0,.05,-.045),(.225,.24,.24)))+.005*np.sin(a*30+4*np.sin(y*11))+.003*np.sin(a*61)
    F.add('capelli',tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(chi,(-.42,-.38,-.45),(.42,.42,.36),.0095))),cp,'pelo','testa')
    for s in(-1,1):F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.042,.080,.270),(s*.150,.090,.220),.016,.008)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.17),(max(s*.02,s*.18),.13,.31),.005))),'#8d857b','pelo','testa')
    # cravatta bianca annodata, panciotto chiaro, marsina scura con il bavero alto
    u=np.linspace(0,2*np.pi,90);F.add('cravatta',unisci(*[tubo(np.stack([(.165+k*.02)*np.sin(u),2.09-k*.05+.012*np.sin(u*3+k),.02+(.165+k*.02)*np.cos(u)],-1),.042,12) for k in(0,1)],palla((0,2.0,.235),.055,12,(1.2,.9,.7)),tubo([(0,2.0,.24),(-.05,1.90,.315),(-.055,1.80,.375)],[.045,.055,.03],10),tubo([(0,2.0,.24),(.05,1.91,.315),(.06,1.83,.37)],[.045,.055,.03],10)),bi,'lino','corpo')
    v,uv=veste([(2.02,.19,0),(1.94,.34,0),(1.82,.42,.0),(1.6,.42,.0),(1.38,.39,.0),(1.22,.40,.0),(1.12,.39,.0)],8,seme=61,nv=90,nu=260,sz=.88);F.add('panciotto',v,'#d8c391','broccato','corpo',uv)
    for k in range(5):F.add('bot%d'%k,palla((0,1.72-k*.12,.385+.004*k),.017,8),'#c9a24a','oro','corpo')
    v2,uv2=veste([(1.98,.30,0),(1.86,.46,.0),(1.6,.465,.01),(1.36,.44,.02),(1.1,.49,.04),(.52,.53,.06)],10,seme=62,nv=110,nu=320,sz=.9);n=v2[0];a=np.arctan2(n[:,0],n[:,2]);ok=np.abs(a)>np.interp(n[:,1],[.5,1.1,1.4,1.9],[1.75,.62,.42,.38]);t=v2[1][ok[v2[1]].all(1)];F.add('marsina',unisci((n,t),(n*V(.975,1,.975),t[:,::-1])),ab,'lino','corpo')
    for s in(-1,1):F.add('bavero_'+('s' if s<0 else 'd'),tubo([(s*.05,2.10,-.215),(s*.20,2.10,-.09),(s*.25,2.04,.08),(s*.235,1.90,.27),(s*.20,1.68,.375)],[.05,.055,.055,.055,.02],12),'#232c40','lino','corpo')
    for s in(-1,1):
        k='s' if s<0 else 'd';F.add('gamba_'+k,tubo([(s*.18,1.18,.0),(s*.195,.80,.015),(s*.2,.62,.02)],np.array([.185,.155,.125]),18),'#d9cfb8','lino','piede_'+k);F.add('calza_'+k,tubo([(s*.2,.64,.02),(s*.2,.42,.0),(s*.2,.12,-.01)],np.array([.115,.115,.07]),16),bi,'lino','piede_'+k);F.piv['piede_'+k]=V(s*.2,0,0)
        braccio(F,s,(s*.36,1.92,0),(s*.54,1.50,.06),(s*.41,1.24,.34),r=(.150,.130,.100),col=ab,mat='lino',polso=(bi,'lino'),seme=s+111,manica=1.05,presa=.2,ms=1.03,carne='#dfae8e')
    scarpe(F,'#1f1b1d');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,foschini=foschini).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
