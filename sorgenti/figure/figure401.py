"""La figura nuova del film prima della tappa 4-1: Gilgamesh. Con Ercole II e Renata di Francia (figure11), che tornano per tutto il quarto anno.
Nessun ritratto dal vero: forse non e' mai esistito. Volto, riccioli in fila e barba a file di riccioli dall'eroe con il leone del palazzo di Khorsabad (Louvre, AO 19862, VIII secolo a.C.), che spesso si mostra come Gilgamesh: il nome non e' sicuro. Gonna a ciuffi di lana come nelle statuette sumere. Colori immaginati.
python3 figure401.py scrive figure.pkl e volti.png con borso, paggio, ercole, renata, gilgamesh nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
u=np.linspace(0,2*np.pi,100)
def gilgamesh():
    F=Fig();O=V(0,2.47,.03);ca='#b9774e';cp='#33241f';oro='#d3a043';tu='#a8412f';la='#efe2c6'
    testa_vera(F,tuple(O),'gilgamesh','gilgamesh-khorsabad.jpg',cp,'#3a2418',carne=ca,taglio='niente',collo=.08,largo=.130,uniforme=.95,luce=.35,occhi_=1.10)
    def cal(p):
        d=ell(p,(0,.070,-.045),(.292,.312,.318));d=np.maximum(d,-(p[...,1]-.10+.9*np.clip(-p[...,2]+.10,0,.35)));return np.maximum(d,-ell(p,(0,.05,-.045),(.225,.24,.24)))
    attacca(F,'capelli',cal,(-.38,-.25,-.42),(.38,.40,.30),.0100,O,cp,'pelo')
    # la fila di riccioli sulla fronte e le due masse di capelli sulle spalle
    L=[]
    for k in range(13):
        a=-1.62+k*.27;L.append(palla((.285*np.sin(a),.185+.02*np.cos(a),-.045+.305*np.cos(a)),.052,14,(1,1.05,.95)))
    for k in range(11):
        a=-1.4+k*.28;L.append(palla((.245*np.sin(a),.265,-.045+.255*np.cos(a)),.047,12))
    for s in(-1,1):
        for r in range(4):
            for c in range(4):L.append(palla((s*(.265+.050*c),-.30-.062*r+.03*c,-.10+.015*r+.03*(c%2)),.040,10))
        for r in range(5):L.append(palla((s*(.272+.006*r),.02-.062*r,-.11),.052,10,(1,1,1.5)))
    v,t=unisci(*L);F.add('ricci',(v+O,t),cp,'pelo','testa')
    F.add('fascia',tubo(np.stack([.300*np.sin(u),.135-.01*np.cos(u),-.045+.312*np.cos(u)],-1)+O,.017,10),oro,'oro','testa')
    # barba: base, poi file di riccioli; quadrata in fondo
    def bb(p):
        y=p[...,1];q=np.stack([np.abs(p[...,0]),y,p[...,2]],-1);d=ell(p,(0,-.215,.085),(.212,.160,.185));d=su(d,cap(p,(0,-.30,.150),(0,-.56,.215),.135,.125),.06);d=su(d,cap(q,(.014,-.098,.290),(.120,-.150,.222),.024,.018),.02);d=ss(d,ell(p,(0,-.148,.300),(.060,.016,.07)),.012);d=np.maximum(d,y+.070);d=np.maximum(d,-.60-y);return np.maximum(d,-(p[...,2]+.02))
    attacca(F,'barba',bb,(-.30,-.68,-.10),(.30,-.05,.44),.0092,O,cp,'pelo')
    L=[]
    for r in range(8):
        y=-.215-.052*r;w=np.interp(y,[-.60,-.36,-.22],[.120,.135,.185]);z=np.interp(y,[-.60,-.36,-.22],[.315,.270,.240]);n=7
        for c in range(n):
            x=(c-(n-1)/2)/((n-1)/2);L.append(palla((x*w*1.02,y+.02*x*x*(r<2),z+.018-.085*x*x),.030,10,(1,1,1.0)))
    v,t=unisci(*L);F.add('ricci_b',(v+O,t),'#6b4c3c','pelo','testa')
    for s in(-1,1):F.add('orecchino_'+('s' if s<0 else 'd'),palla(tuple(O+V(s*.292,-.10,.015)),.026,12,(1,1.4,1)),oro,'oro','testa')
    PR=[(2.05,.17,0),(1.96,.33,0),(1.83,.43,.01),(1.60,.425,.03),(1.36,.385,.05),(1.20,.43,.07),(.95,.50,.09),(.60,.55,.11),(.30,.57,.12)]
    v,uv=veste(PR,10,seme=401,nv=130,nu=300,sz=.86,prof_p=.05);F.add('tunica',v,tu,'lino','corpo',uv);R=lambda y:np.interp(y,[p[0] for p in PR][::-1],[p[1] for p in PR][::-1])
    # gonna a cinque balze di ciuffi
    L=[];g=np.random.default_rng(401)
    for r in range(5):
        y0=1.22-.185*r;n=30+2*r
        for k in range(n):
            a=2*np.pi*(k+.5*(r%2))/n;ra=R(y0)+.035;b=R(y0-.21)+.075;c=.86;p=np.stack([V(ra*np.sin(a),y0,ra*c*np.cos(a)),V((ra+b)/2*1.02*np.sin(a),y0-.10,(ra+b)/2*1.02*c*np.cos(a)),V(b*np.sin(a+.02*g.uniform(-1,1)),y0-.215,b*c*np.cos(a))]);L.append(tubo(p,np.array([.020,.040,.012]),7))
    F.add('gonna',unisci(*L),la,'pelo','corpo')
    F.add('cintura',tubo(np.stack([(R(1.26)+.035)*np.sin(u),1.26-.015*np.cos(u),(R(1.26)+.035)*.86*np.cos(u)],-1),.034,10),oro,'oro')
    # scialle con la frangia, di traverso
    L=[];Q=[]
    for k in range(60):
        x=mix_(-.36,.34,k/59);y=1.44+.78*(x+.36);r=R(y)+.030;z=np.sqrt(max(.002,r*r-x*x))*.87+.01;Q.append((x,y,z))
        if k%2==0:L.append(tubo(np.array([(x,y-.01,z+.01),(x+.004,y-.10,z+.022)]),np.array([.012,.005]),6))
    F.add('scialle',unisci(tubo(np.array(Q),.034,10),*L),'#e0a63a','lino','corpo')
    F.add('scollo',tubo(np.stack([.175*np.sin(u),2.03+.012*np.cos(u),.02+.165*np.cos(u)],-1),.020,8),'#e0a63a','lino')
    for s in(-1,1):
        braccio(F,s,(s*.375,1.90,0),(s*.55,1.50,.08),(s*.34,1.36,.42),r=(.150,.115,.082),col=ca,mat='pelle',polso=(oro,'oro'),seme=s+401,manica=1.0,presa=.25,ms=1.06,carne=ca)
        F.add('spalla_'+('s' if s<0 else 'd'),mesh(lambda p:ell(p,(s*.385,1.86,.0),(.150,.165,.175)),(min(s*.2,s*.56),1.66,-.2),(max(s*.2,s*.56),2.05,.2),.011),tu,'lino','braccio_'+('s' if s<0 else 'd'))
    scarpe(F,'#7a5234');return F
mix_=lambda a,b,t:a+(b-a)*t
if __name__=='__main__':
    import pickle,time;import figure11;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole=figure11.ercole,renata=figure11.renata,gilgamesh=gilgamesh).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
