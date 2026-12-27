"""Le figure nuove del film prima della tappa 2-1: Isabella d'Este bambina e Ötzi.
Isabella: volto dall'affresco del soffitto di Palazzo Costabili a Ferrara, dove due ragazze con il liuto sono dette Isabella e Beatrice d'Este (l'identificazione e' tradizionale). Capelli crespi con il cordoncino, collana e vestito da li'.
Ötzi: nessun ritratto possibile, volto immaginato sui dati del 2023 (pelle scura, pochi capelli); cappello d'orso, giacca di pelli a strisce, cintura, gambali e ascia dalla copia dei vestiti esposta all'Archeoparc.
python3 figure201.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, otzi nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca,pelo_
from figure4 import scarpe
from figure15 import gambe
u=np.linspace(0,2*np.pi,100)
def bimba(F):   # dal volto dell'affresco a quello di una bambina: naso piu' corto e meno sporgente, mento piu' piccolo
    F=F.copy();n=F[1].copy();g=np.exp(-(F[:,0]/.050)**2-((F[:,1]-n[1])/.060)**2);F[:,2]-=.030*g;F[:,1]+=.024*g;b=F[:,1]<-.06;F[b,1]=-.06+(F[b,1]+.06)*.88;F[:,0]*=1+.05*np.exp(-((F[:,1]+.07)/.05)**2);return F
def isabella():
    F=Fig();O=V(0,2.12,.03);cp='#a8723a';bl='#2c3260';bi='#f3ead8';ca='#f0c8a6';oro='#c99a45'
    testa_vera(F,tuple(O),'isabella','isabella-garofalo.jpg',cp,'#5d6a62',carne=ca,taglio='niente',collo=.045,largo=.098,uniforme=.8,luce=.7,occhi_=1.34,naso=.55,profilo=bimba)
    def chi(p):   # lisci in alto con la riga, poi crespi e lunghi fin sulle spalle
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);R=.285+.075*sm(.02,-.22,y);d=ell(p,(0,.072,-.035),(.304,.322,.330));c=np.sqrt(p[...,0]**2+((p[...,2]+.05)/.98)**2)-R;d=np.where(y<.05,c,d)
        on=.020*np.sin(y*62+a*2)*sm(.06,-.06,y)+.007*np.sin(a*34)*sm(.05,-.05,y);d=d-on;d=np.maximum(d,-.47-y-.014*np.sin(a*8));d=np.maximum(d,-(np.where(y<.02,np.sqrt(p[...,0]**2+(p[...,2]+.05)**2)-.225,ell(p,(0,.045,-.045),(.230,.240,.240)))))
        vi=np.maximum(ax-(.205-.0*y),-(p[...,2]-.02));vi=np.maximum(vi,y-(.165-.10*(p[...,0]/.2)**2));d=ss(d,vi,.02);return d+.012*np.exp(-(p[...,0]/.010)**2)*sm(.15,.25,y)
    attacca(F,'capelli',chi,(-.44,-.52,-.46),(.44,.42,.36),.0095,O,cp,'pelo')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.046,.109,.252),(s*.138,.106,.210),.007,.003),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#8a6236','pelo')
    a=u;F.add('cordone',tubo(np.stack([.300*np.sin(a),2.12+.215-.055*(1-np.cos(a))/2+0*a,.03-.035+.318*np.cos(a)],-1),.0075,7),'#1f1a20','cuoio','testa');c=V(.27,2.325,.10);F.add('fiocchetto',unisci(palla(tuple(c+V(.012,.02,0)),.022,8,(.5,1,1.2)),palla(tuple(c+V(.012,-.02,.01)),.022,8,(.5,1,1.2))),'#1f1a20','cuoio','testa')
    F.add('petto',mesh(lambda p:np.maximum(ell(p,(0,1.72,.06),(.17,.17,.18)),-(p[...,2]-.03)),(-.2,1.5,.0),(.2,1.92,.30),.0095),ca,'pelle','corpo')
    v,uv=veste([(1.80,.17,0),(1.74,.27,0),(1.62,.315,.0),(1.46,.300,.0),(1.34,.268,.0),(1.27,.275,.02),(1.10,.37,.08),(.75,.48,.12),(.35,.56,.14),(.05,.62,.16)],18,seme=201,nv=140,nu=300,sz=.88);F.add('veste',v,bl,'velluto','corpo',uv)
    w=np.linspace(-1.5,1.5,90);q=np.linspace(0,1,8)[:,None];r=.262+.052*q;S=np.stack([(r*np.sin(w)[None]+0*q),1.775-.115*q-.055*np.cos(w)[None]**2+.0*q,(.02+(r*.90+.016+.007*np.sin(w*42)[None])*np.cos(w)[None])],-1);vv,tt=griglia(S,False);n_=normali(vv,tt);F.add('camicia',unisci((vv,tt),(vv-n_*.012,tt[:,::-1])),bi,'lino','corpo')
    F.add('scollo',tubo(S[0],.011,7),oro,'oro','corpo');F.add('laccetti',unisci(*[tubo(np.stack([.300*np.sin(x)+np.array([0,.012*s,.022*s]),1.70-.05*np.cos(x)**2-np.array([0,.045,.085]),.03+.290*np.cos(x)+np.array([.012,.014,.018])],-1),.0065,6) for x in np.linspace(-.95,.95,6) for s in(-1,1)]),'#1f1a20','cuoio','corpo')
    F.add('collana',unisci(*[palla((.215*np.sin(x),1.795-.085*np.cos(x)**2,.02+.225*np.cos(x)),.014 if k%3 else .020,8) for k,x in enumerate(np.linspace(-1.5,1.5,22))]),'#2a2026','gemma','corpo');F.add('cinta',tubo(np.stack([.283*np.sin(u),1.305+0*u,.283*.9*np.cos(u)],-1),.018,8),oro,'oro','corpo')
    for s in(-1,1):
        braccio(F,s,(s*.265,1.64,0),(s*.40,1.32,.08),(s*.22,1.24,.38),r=(.105,.095,.064),col=bl,mat='velluto',polso=(bi,'lino'),seme=s+201,manica=1.15,presa=.25,ms=.80,carne=ca)
    scarpe(F,'#5a2f1a');return F
def otzi():
    F=Fig();O=V(0,2.25,.03);cp='#241c18';ca='#a8724e';b1='#4a3022';b2='#a07048'
    testa_vera(F,tuple(O),'prisciani','schifanoia-cavalieri.jpg',cp,'#3a281c',carne=ca,taglio='niente',collo=.055,largo=.120,uniforme=.95,luce=.55)
    def barba(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.215,.10),(.215,.150,.185));d=su(d,cap(q,(.215,-.03,.05),(.150,-.17,.13),.032,.05),.04);d=ss(d,ell(p,(0,-.088,.30),(.115,.062,.10)),.02);return d+.007*np.sin(a*26+3*np.sin(y*22))+.004*np.sin(y*60)
    attacca(F,'barba',barba,(-.30,-.42,-.05),(.30,.03,.34),.0075,O,cp,'pelo')
    attacca(F,'baffi',lambda p:cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.008,-.098,.296),(.110,-.135,.245),.020,.014)+.002*np.sin(p[...,0]*220),(-.17,-.19,.17),(.17,-.05,.34),.0055,O,cp,'pelo')
    attacca(F,'nuca',lambda p:np.maximum(np.maximum(np.maximum(ell(p,(0,.0,-.06),(.292,.30,.30)),-.30-p[...,1]),p[...,2]-.03)+.006*np.sin(np.arctan2(p[...,0],p[...,2])*30),-ell(p,(0,.04,-.045),(.23,.24,.24))),(-.36,-.36,-.42),(.36,.22,.10),.0095,O,cp,'pelo')
    def orso(p):
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.215,-.04),(.335,.250,.345));d=np.maximum(d,.150+.03*np.cos(a)-y);return d+.016*np.sin(a*19+4*np.sin(y*14))*np.sin(y*36+a*3)+.008*np.sin(a*47+y*60)
    attacca(F,'cappello',orso,(-.42,.08,-.46),(.42,.54,.38),.0095,O,'#3a2418','pelo')
    for s in(-1,1):F.add('sottogola_'+('s' if s<0 else 'd'),tubo(np.array([O+V(s*.29,.17,.02),O+V(s*.292,-.05,.02),O+V(s*.25,-.20,.03),O+V(s*.19,-.31,.06),O+V(s*.17,-.46,.10)]),.012,7),'#c79a6a','cuoio','testa')
    prof=[(1.92,.15,0),(1.86,.29,0),(1.74,.385,.01),(1.52,.385,.03),(1.32,.345,.03),(1.22,.350,.03),(1.02,.43,.05),(.80,.485,.06)]
    # giacca fatta di strisce verticali di pelle, chiare e scure
    v,uv=veste(prof,12,seme=211,sz=.86,nv=130,nu=300,prof_p=.05);vv,tt=v;c=vv[tt].mean(1);k=np.floor(((np.arctan2(c[:,0],c[:,2])/(2*np.pi))%1)*14+.5).astype(int)%2
    for j,col in enumerate((b1,b2)):F.add('giacca%d'%j,(vv,tt[k==j]),col,'pelo','corpo')
    F.add('orlo',pelliccia(np.stack([.485*np.sin(u),.80+0*u,.485*.86*np.cos(u)],-1),.030,3),b1,'pelo','corpo');F.add('collo_pelo',pelliccia(np.stack([.165*np.sin(u),1.90-.03*np.cos(u),.02+.165*np.cos(u)],-1),.050,5),b2,'pelo','corpo')
    F.add('cintura',tubo(np.stack([.366*np.sin(u),1.265-.012*np.cos(u),.03+.366*.88*np.cos(u)],-1),.030,9),'#d9c4a0','cuoio');F.add('borsa',mesh(lambda p:ell(p,(.16,1.20,.355),(.085,.075,.045)),(.05,1.10,.28),(.27,1.30,.43),.008),'#c0a07a','cuoio','corpo')
    gambe(F,'#c9ab84','#c9ab84','#6a4a30')
    for s in(-1,1):
        braccio(F,s,(s*.335,1.74,0),(s*.50,1.38,.10),(s*.30,1.28,.42),r=(.140,.125,.092),col=b1,mat='pelo',polso=(b2,'pelo'),seme=s+211,manica=1.1,presa=.75 if s>0 else .25,ms=1.0,carne=ca)
    # l'ascia: manico di tasso piegato, lama di rame
    A=V(.30,1.20,.47);F.add('manico',tubo(np.array([A+V(0,-.34,-.02),A,A+V(.0,.42,.02),A+V(0,.50,.05),A+V(0,.505,.17)]),.021,9),'#7a4a28','cuoio','braccio_d');F.add('legatura',tubo(np.array([A+V(0,.505,.12),A+V(0,.505,.20)]),.034,10),'#3a2a20','cuoio','braccio_d');F.add('lama',mesh(lambda p:np.maximum(np.abs(p[...,0])-.012-.0*p[...,1],np.maximum(np.abs(p[...,1])-(.030+.16*np.clip(p[...,2],0,1)),np.abs(p[...,2]-.07)-.075)),(-.03,-.08,-.02),(.03,.08,.16),.0045),'#c97a4a','oro','braccio_d');q=F.p['lama'];q['v']=q['v']+(A+V(0,.505,.19));return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,otzi=otzi).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
