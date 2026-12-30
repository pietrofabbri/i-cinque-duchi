"""Pezzi comuni alle figure del quarto anno: vesti, mantelli, turbanti, capelli raccolti. Ogni figura4NN.py mette il volto e quello che la distingue."""
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
u=np.linspace(0,2*np.pi,100)
LUNGA=[(2.05,.17,0),(1.98,.32,0),(1.86,.43,.005),(1.60,.44,.02),(1.32,.43,.04),(.95,.49,.07),(.55,.55,.10),(.10,.60,.13)]
DONNA=[(2.04,.16,0),(1.97,.29,0),(1.86,.375,.005),(1.66,.37,.01),(1.42,.305,.01),(1.33,.315,.03),(1.05,.45,.08),(.60,.60,.13),(.05,.72,.17)]
def raggio(P,y):return np.interp(y,[p[0] for p in P][::-1],[p[1] for p in P][::-1])
def corpo(F,col,mat='lino',P=LUNGA,seme=400,pieghe=16,sz=.87,cinta=None,mani=(.25,.25),man=None,manica=1.15,polso=None,carne='#e0b090',sc='#2a2018',mm=None,scollo=None,ms=1.0,bassi=True,prof_p=.10):
    """veste intera con maniche. bassi: scarpe"""
    v,uv=veste(P,pieghe,seme=seme,sz=sz,nv=140,nu=320,prof_p=prof_p);F.add('veste',v,col,mat,'corpo',uv)
    if cinta:y=1.32;r=raggio(P,y)+.022;F.add('cintura',tubo(np.stack([r*np.sin(u),y-.02*np.cos(u),.03+r*sz*np.cos(u)],-1),.030,8),cinta,'oro' if cinta in('#d3a043','#c99a45') else 'cuoio','corpo')
    if scollo:F.add('scollo',tubo(np.stack([.160*np.sin(u),2.085+.014*np.cos(u),.02+.155*np.cos(u)],-1),.028,10),scollo,'lino','corpo')
    w=P[2][1]/.43
    for s,p in zip((-1,1),mani):braccio(F,s,(s*.345*w,1.88,0),(s*.53*w,1.48,.10),(s*.31*w,1.38,.44),r=(.158*w,.142*w,.100*w),col=man or col,mat=mm or mat,polso=polso or (col,'lino'),seme=s+seme,manica=manica,presa=p,ms=ms,carne=carne)
    if bassi:scarpe(F,sc)
    return P
def mantello(F,col,P=LUNGA,mat='velluto',seme=440,apre=.55,largo=.075,orlo=None,sz=.89,basso=.12,collo=None,om=None):
    """sopravveste aperta davanti: apre = mezzo angolo dell'apertura"""
    Q=[(y,r+largo,q+.02) for y,r,q in P if y>basso] ;v,uv=veste(Q,14,seme=seme,sz=sz,nv=130,nu=320,prof_p=.07);n,t=v;a=np.abs(np.arctan2(n[:,0],n[:,2]));ap=apre*np.interp(n[:,1],[basso,1.2,1.95],[1.1,1.0,.55]);ok=a>ap;F.add('mantello',(n,t[ok[t].all(1)]),col,mat,'corpo',uv)
    y=np.linspace(2.0,max(basso+.06,.14),60)
    for s in(-1,1):
        a=apre*np.interp(y,[basso,1.2,1.95],[1.1,1.0,.55])+.03;r=raggio(P,y)+largo+.012;F.add('orlo_'+('s' if s<0 else 'd'),tubo(np.stack([s*r*np.sin(a),y,r*sz*np.cos(a)+.0],-1),np.interp(y,[.1,1.6,2.0],[.030,.040,.050])*(1.6 if om=='pelo' else 1),10),orlo or col,om or mat,'corpo')
    if collo:w=np.linspace(-2.3,2.3,60);F.add('bavero',tubo(np.stack([.30*np.sin(w+np.pi),1.985+.05*np.cos(w),-.02+.26*np.cos(w+np.pi)],-1),.080,12),collo,om or mat,'corpo')
def turbante(F,O,col,r=(.400,.200,.390),y=.27,giri=46,mat='lino',gemma=None,piu=None):
    def tb(p):
        x,q,z=p[...,0],p[...,1]-y,p[...,2]+.05;d=ell(np.stack([x,q,z],-1),(0,0,0),r);a=np.arctan2(x,z);d=d+.018*np.sin(q*giri+a*2.0+1.2*np.sin(a*2))-.010*np.cos(a*3);return np.maximum(d,-ell(p,(0,.02,-.02),(.272,.300,.300)))
    attacca(F,'turbante',tb,(-r[0]-.08,y-r[1]-.08,-.08-r[2]),(r[0]+.08,y+r[1]+.08,r[2]+.04),.0105,O,col,mat)
    if piu:F.add('calotta',palla(tuple(O+V(0,y+r[1]*.55,-.05)),.17,18,(1.1,1.0,1.1)),piu,'velluto','testa')
    if gemma:c=O+V(0,y+.02,r[2]-.045);F.add('gemma_o',palla(tuple(c),.055,14,(1,1.2,.5)),'#d3a043','oro','testa');F.add('gemma',palla(tuple(c+V(0,0,.024)),.030,12),gemma,'gemma','testa')
def calotta_capelli(F,O,col,fronte=.16,lungo=-.19,lati=.205,nome='capelli',mosso=.0035,spesso=.018):
    """capelli aderenti con la fronte libera"""
    def chi(p):
        d=ell(p,(0,.055,-.045),(.290+spesso,.300+spesso,.306+spesso));vi=np.maximum(np.abs(p[...,0])-lati,-(p[...,2]-.02));vi=np.maximum(vi,p[...,1]-fronte);d=ss(d,vi,.02);d=np.maximum(d,lungo-p[...,1]);d=np.maximum(d,-ell(p,(0,.045,-.045),(.235,.245,.245)));return d+mosso*np.sin(p[...,0]*150+p[...,1]*40)
    attacca(F,nome,chi,(-.42,lungo-.06,-.44),(.42,.44,.36),.0092,O,col,'pelo')
def sopracciglia(F,O,col,sp=.012):
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.042,.086,.268),(s*.150,.097,.218),sp,sp*.5)+.002*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.05,.18),(max(s*.02,s*.18),.13,.31),.005,O,col,'pelo')
def baffi(F,O,col,giu=-.17,largo=.12,sp=.020):
    attacca(F,'baffi',lambda p:ss(cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.012,-.098,.290),(largo,giu,.225),sp,sp*.45),ell(p,(0,-.146,.300),(.055,.013,.07)),.012)+.004*np.sin(p[...,0]*120),(-.2,giu-.06,.16),(.2,-.05,.34),.005,O,col,'pelo')
def collana(F,col='#d3a043',y=1.80,mat='oro',n=17,r=.030,z=.40,w=.24):
    t=np.linspace(-1,1,n);F.add('collana',unisci(*[palla((a*w,y+.20*abs(a)**1.7,z-.14*a*a),r if i%2==0 else r*.7,10) for i,a in enumerate(t)]),col,mat,'corpo')
def salva(altri=(),**N):
    """scrive figure.pkl e volti.png con borso, paggio, ercole, renata e le figure date"""
    import pickle,time;import figure11;D={};T=dict(borso=f.borso,paggio=f.paggio,ercole=figure11.ercole,renata=figure11.renata);T.update(N)
    for n,g in T.items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
CORTA=[(2.05,.17,0),(1.98,.32,0),(1.86,.42,.005),(1.60,.42,.03),(1.36,.39,.05),(1.10,.44,.07),(.74,.50,.10)]
def abito_corto(F,col,gilet,calze='#ece4d2',brache=None,seme=440,mani=(.3,.3),carne='#e0b090',bottoni='#d3a043',orlo=None,sc='#2a2018',mat='velluto',apre=.62,mg='broccato',polso=None,nb=7,basso=.70,manica=1.12,ms=1.0):
    """giacca lunga al ginocchio, gilet, brache e calze: da fine Seicento a fine Ottocento, cambiando i colori"""
    P=CORTA;corpo(F,gilet,mat=mg,P=P,seme=seme,pieghe=6,mani=mani,man=col,mm=mat,polso=polso or(orlo or col,'lino'),carne=carne,sc=sc,prof_p=.03,manica=manica,ms=ms)
    for s in(-1,1):
        q='piede_'+('s' if s<0 else 'd');F.add('calza_'+q[-1],tubo([(s*.2,.62,.0),(s*.2,.36,-.01),(s*.2,.10,-.01)],np.array([.125,.120,.080]),18),calze,'lino',q);F.add('braca_'+q[-1],tubo([(s*.2,.95,.02),(s*.2,.72,.01),(s*.2,.55,.0)],np.array([.17,.165,.140]),18),brache or col,mat,q)
    mantello(F,col,P=P,mat=mat,seme=seme+1,apre=apre,largo=.050,orlo=orlo or col,basso=basso)
    if bottoni:
        y=np.linspace(1.80,.95,nb);r=raggio(P,y);F.add('bottoni',unisci(*[palla((0,a,b*.87+.02+np.interp(a,[1.1,1.6],[.06,.02])),.026,10) for a,b in zip(y,r)]),bottoni,'oro','corpo')
    return P
def pizzo_collo(F,col='#f6f0e2',lungo=.36,z=.42):
    """cravatta bianca a due lembi"""
    F.add('cravatta_g',tubo(np.stack([.185*np.sin(u),2.10+.012*np.cos(u),.03+.175*np.cos(u)],-1),.052,12),col,'lino','corpo');F.add('cravatta',unisci(*[tubo([(s*.02,2.06,.20),(s*.05,1.96,.34),(s*.055,2.05-lungo,z)],np.array([.035,.055,.075]),12) for s in(-1,1)]),col,'lino','corpo')
def completo(F,gi,sc,ca,carne='#e0b090',righe=None,panta=None,gilet=None,seme=461,mani=(.35,.35),fior=None):
    """giacca, camicia, cravatta e pantaloni: Novecento. Dalla figura di Natta (figure26)"""
    from figure15 import gambe
    prof=[(2.09,.15,0),(2.01,.29,0),(1.90,.39,.01),(1.68,.40,.03),(1.45,.37,.04),(1.30,.39,.05),(1.10,.44,.06),(.90,.475,.07)]
    v,uv=veste(prof,9,seme=seme,sz=.86,nv=130,nu=300,prof_p=.05);F.add('giacca',v,gi,'velluto','corpo',uv)
    F.add('colletto',tubo(np.stack([.150*np.sin(u),2.10+.018*np.cos(u),.02+.148*np.cos(u)],-1),.042,10),'#f6f2ea','lino','corpo');R=lambda y:raggio(prof,y)*.86
    def lembo(x0,x1,r,y0=2.02,y1=1.40,alza=.012):
        y=np.linspace(y0,y1,40);q=np.linspace(-1,1,9);C=np.interp(y,[y1,y0],[x1,x0])[:,None];W=np.interp(y,[y1,(y0+y1)/2,y0],r)[:,None];X=C+q[None]*W;Rr=R(y)[:,None];Z=np.sqrt(np.maximum(.01,Rr**2-(X*.86)**2))+alza*(1.2-q[None]**2*.6)+.02;S=np.stack([X,np.repeat(y[:,None],9,1),Z],-1);v,t=griglia(S,False);n=normali(v,t);t=t if n[:,2].mean()>0 else t[:,::-1];return unisci((v,t),(v-V(0,0,.02),t[:,::-1]))
    F.add('camicia',lembo(0,0,(.01,.075,.12),2.05,1.55,.012),'#f6f2ea','lino','corpo')
    if gilet:F.add('gilet',lembo(0,0,(.01,.05,.09),1.78,1.42,.022),gilet,'velluto','corpo')
    F.add('cravatta',lembo(0,.01,(.030,.075,.050),2.04,1.52,.045),sc,'lino','corpo');F.add('nodo',palla((0,2.03,.275),.058,16,(1.1,.9,.8)),sc,'velluto','corpo')
    for s in(-1,1):F.add('risvolto_'+('s' if s<0 else 'd'),lembo(s*.17,s*.02,(.015,.085,.05),2.02,1.42,.030),tuple(gi) if not isinstance(gi,str) else '#'+''.join('%02x'%min(255,int(int(gi[i:i+2],16)*1.0)+16) for i in(1,3,5)),'velluto','corpo')
    if righe:F.add('righe',unisci(*[tubo(np.array([V(-.052,y,float(R(y))+.075),V(.056,y+.055,float(R(y+.055))+.075)]),.0075,6) for y in np.linspace(1.60,1.92,6)]),righe,'lino','corpo')
    F.add('bottoni',unisci(*[palla((.03,y,float(R(y))+.035),.021,10,(1,1,.5)) for y in(1.36,1.22,1.08)]),'#23252b','cuoio','corpo');gambe(F,panta or gi,panta or gi,'#1b1819')
    if fior:F.add('fazzoletto',palla((-.19,1.80,float(R(1.8))-.01),.045,10,(1,.7,.4)),fior,'lino','corpo')
    for s in(-1,1):braccio(F,s,(s*.345,1.91,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.140,.125,.085),col=gi,mat='velluto',polso=('#f6f2ea','lino'),seme=s+seme,manica=1.12,presa=mani[0 if s<0 else 1],ms=1.0,carne=carne)
def occhiali(F,O,col='#8a7a5a',r=.066,dx=.105,y=.035,z=.315,sp=.0085,ponte=.02):
    """tondi, con le stanghette"""
    P=[]
    for s in(-1,1):P.append(tubo(np.stack([s*dx+r*np.sin(u),y+r*np.cos(u),z-.025*np.abs(np.sin(u))*(np.sin(u)*s>0)+0*u],-1)+O,sp,7));P.append(tubo([tuple(O+V(s*(dx+r),y+.01,z-.03)),tuple(O+V(s*.262,y+.012,.16)),tuple(O+V(s*.275,y+.012,.0))],sp,7))
    P.append(tubo([tuple(O+V(-dx+r-.004,y+.015,z)),tuple(O+V(0,y+ponte+.012,z+.012)),tuple(O+V(dx-r+.004,y+.015,z))],sp,7));F.add('occhiali',unisci(*P),col,'oro','testa')
