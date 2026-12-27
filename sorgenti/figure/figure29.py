"""La figura nuova del film prima della tappa 1-29: Michelangelo Antonioni (1912-2007), regista.
Da una fotografia degli anni Sessanta (Commons, Michelangelo_Antonioni_portrait_(cropped).jpg): capelli scuri tirati indietro, sopracciglia folte, giacca chiara, cravatta scura. I colori sono immaginati.
python3 figure29.py scrive figure.pkl e volti.png con borso, paggio, antonioni nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca
from figure15 import gambe
def antonioni():
    F=Fig();O=V(0,2.45,.03);ca='#dfab8a';cp='#2f2622';gi='#b9a88c';sc='#23252e'
    testa_vera(F,tuple(O),'antonioni','antonioni.jpg',cp,'#4a3324',carne=ca,taglio='niente',collo=.07,largo=.122,simm=.9,uniforme=.88,luce=.62)
    def pettinati(p):   # capelli scuri tirati indietro, onde basse
        a=np.arctan2(p[...,0],p[...,2]);w=np.abs(a);y=p[...,1];d=ell(p,(0,.080,-.050),(.302,.308,.318));fr=.285-.07*sm(.45,.95,w)-.36*sm(1.12,1.60,w);d=np.maximum(d,-(y-fr));d=np.maximum(d,-.045-y);d=np.maximum(d,-ell(p,(0,.06,-.045),(.228,.243,.243)));return d+.0075*np.sin(a*26+3.0*np.sin(p[...,2]*9))+.003*np.sin(a*57+p[...,2]*20)
    attacca(F,'capelli',pettinati,(-.40,-.18,-.42),(.40,.44,.36),.0090,O,cp,'pelo')
    prof=[(2.09,.15,0),(2.01,.29,0),(1.90,.39,.01),(1.68,.40,.03),(1.45,.37,.04),(1.30,.39,.05),(1.10,.44,.06),(.90,.475,.07)]
    v,uv=veste(prof,9,seme=291,sz=.86,nv=130,nu=300,prof_p=.05);F.add('giacca',v,gi,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.150*np.sin(u),2.10+.018*np.cos(u),.02+.148*np.cos(u)],-1),.042,10),'#f6f2ea','lino')
    yy=np.linspace(2.02,.95,60);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])*.86
    def lembo(x0,x1,col,nome,r,y0=2.02,y1=1.40,alza=.012):   # una striscia di stoffa che segue il petto
        y=np.linspace(y0,y1,40);q=np.linspace(-1,1,9);C=np.interp(y,[y1,y0],[x1,x0])[:,None];W=np.interp(y,[y1,(y0+y1)/2,y0],r)[:,None];X=C+q[None]*W;Rr=R(y)[:,None];Z=np.sqrt(np.maximum(.01,Rr**2-(X*.86)**2))+alza*(1.2-q[None]**2*.6)+.02;S=np.stack([X,np.repeat(y[:,None],9,1),Z],-1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];return nome,unisci((v,t),(v-V(0,0,.02),t[:,::-1])),col
    for a in(lembo(0,0,'#f6f2ea','camicia',(.01,.075,.12),2.05,1.55,.012),lembo(0,.01,sc,'cravatta',(.030,.075,.050),2.04,1.52,.045),lembo(-.17,-.02,'#a39277','risvolto_s',(.015,.085,.05),2.02,1.42,.030),lembo(.17,.02,'#a39277','risvolto_d',(.015,.085,.05),2.02,1.42,.030)):F.add(a[0],a[1],a[2],'lino' if 'c' in a[0][:1] else 'velluto','corpo')
    F.add('nodo',palla((0,2.03,.275),.058,16,(1.1,.9,.8)),sc,'velluto','corpo');F.add('bottoni',unisci(*[palla((.03,y,float(R(y))+.035),.021,10,(1,1,.5)) for y in(1.36,1.22,1.08)]),'#6a5a44','cuoio','corpo')
    gambe(F,'#4a4a50','#4a4a50','#1b1819')
    for s in(-1,1):braccio(F,s,(s*.345,1.91,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.140,.125,.085),col=gi,mat='velluto',polso=('#f6f2ea','lino'),seme=s+291,manica=1.12,presa=.35,ms=1.0,carne=ca)
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,antonioni=antonioni).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
