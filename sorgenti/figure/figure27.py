"""La figura nuova del film prima della tappa 1-27: Teodoro Bonati (1724-1820), matematico e ingegnere delle acque.
Volto, parrucca, sciarpa e giubba dall'incisione di Dalla Valle e Dolcetti del 1813 (Commons). I colori sono immaginati.
python3 figure27.py scrive figure.pkl e volti.png con borso, paggio, bonati nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure15 import gambe
def bonati():
    F=Fig();O=V(0,2.45,.03);ca='#e0ac8c';cp='#e4ded2';gi='#6d5a49';sc='#f1ebde'
    testa_vera(F,tuple(O),'bonati','bonati-1813.jpg',cp,'#5a5248',carne=ca,taglio='niente',collo=.07,largo=.122,simm=.8,uniforme=.86,luce=.62)
    def parrucca(p):   # parrucca corta incipriata, fronte libera
        a=np.arctan2(p[...,0],p[...,2]);w=np.abs(a);y=p[...,1];d=ell(p,(0,.085,-.050),(.318,.325,.325));fr=.205-.34*sm(.72,1.30,w);d=np.maximum(d,-(y-fr));d=np.maximum(d,-.17-y);d=np.maximum(d,-ell(p,(0,.06,-.045),(.232,.246,.246)));return d+.0055*np.sin(a*38+3*np.sin(y*30))*np.sin(y*52+2*np.sin(a*17))+.004*np.sin(a*9+y*20)
    attacca(F,'parrucca',parrucca,(-.42,-.24,-.44),(.42,.46,.36),.0090,O,cp,'pelo')
    for s in(-1,1):
        k='s' if s<0 else 'd';F.add('ricciolo_'+k,unisci(*[tubo(np.array([[s*.30,y0,-.17],[s*.315,y0,-.05],[s*.305,y0,.075]])+O,np.array([.045,.058,.045]) if False else .050,12) for y0 in(-.075,-.165)]),cp,'pelo','testa')
    c=np.array([[0,.02,-.34],[0,-.12,-.40],[0,-.34,-.40]]);F.add('coda',tubo(c+O,.045,10),cp,'pelo','testa');F.add('fiocco',palla(tuple(O+V(0,-.10,-.42)),.06,14,(1.7,.8,.6)),'#2b2622','velluto','testa')
    prof=[(2.09,.15,0),(2.01,.29,0),(1.90,.39,.01),(1.68,.40,.03),(1.45,.37,.04),(1.30,.39,.05),(1.10,.44,.06),(.90,.475,.07)]
    v,uv=veste(prof,9,seme=271,sz=.86,nv=130,nu=300,prof_p=.05);F.add('giacca',v,gi,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.150*np.sin(u),2.10+.018*np.cos(u),.02+.148*np.cos(u)],-1),.042,10),'#f6f2ea','lino')
    yy=np.linspace(2.02,.95,60);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])*.86
    def lembo(x0,x1,col,nome,r,y0=2.02,y1=1.40,alza=.012):   # una striscia di stoffa che segue il petto
        y=np.linspace(y0,y1,40);q=np.linspace(-1,1,9);C=np.interp(y,[y1,y0],[x1,x0])[:,None];W=np.interp(y,[y1,(y0+y1)/2,y0],r)[:,None];X=C+q[None]*W;Rr=R(y)[:,None];Z=np.sqrt(np.maximum(.01,Rr**2-(X*.86)**2))+alza*(1.2-q[None]**2*.6)+.02;S=np.stack([X,np.repeat(y[:,None],9,1),Z],-1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];return nome,unisci((v,t),(v-V(0,0,.02),t[:,::-1])),col
    w=np.linspace(0,2*np.pi,100);F.add('sciarpa',unisci(*[tubo(np.stack([(.165+.012*k)*np.sin(w),2.12-.045*k+.012*np.sin(w*2+k),.02+(.165+.012*k)*np.cos(w)],-1),.034,10) for k in range(4)]),sc,'lino','corpo');F.add('abbottonatura',tubo(np.stack([0*yy,yy,R(yy)+.022],-1),.012,8),'#54443a','velluto','corpo')
    F.add('bottoni',unisci(*[palla((.055,y,float(R(y))+.030),.036,14,(1,1,.45)) for y in(1.82,1.62,1.42,1.22,1.05)]),'#8a745e','cuoio','corpo')
    gambe(F,'#4f463d','#4f463d','#2a211c')
    for s in(-1,1):braccio(F,s,(s*.345,1.91,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.140,.125,.085),col=gi,mat='velluto',polso=('#54443a','velluto'),seme=s+271,manica=1.12,presa=.75 if s>0 else .25,ms=1.0,carne=ca)
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,bonati=bonati).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
