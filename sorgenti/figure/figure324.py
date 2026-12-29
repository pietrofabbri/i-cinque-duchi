"""La figura nuova del film prima della tappa 3-24: Albrecht Dürer.
Volto, capelli a riccioli lunghi, barba e veste marrone con la pelliccia dal suo autoritratto del 1500 (Alte Pinakothek, Monaco).
python3 figure324.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, durer nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
def durer():
    F=Fig();O=V(0,2.47,.03);ca='#dba57e';ne='#7a4a28';pe='#5a3420';ch='#7c4a2a';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'durer','durer-1500.jpg',ch,'#5a4a34',carne=ca,taglio='niente',collo=.055,largo=.112,uniforme=.9,luce=.55);barba(F,O,ch,giu=.30,largo=.175)
    def chioma(p):   # la calotta con la riga in mezzo, poi le trecce di riccioli
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];d=ell(p,(0,.070,-.050),(.312,.315,.330));c=np.sqrt(p[...,0]**2+((p[...,2]+.055)/.98)**2)-(.312+.05*sm(.04,-.25,y));d=np.where(y<.05,c,d)
        d=d-.010*np.sin(y*40+np.abs(a)*5)*sm(.22,-.02,y)-.006*np.sin(a*30+3*np.sin(y*8));d=np.maximum(d,-.40-y);d=np.maximum(d,-(np.where(y<.02,np.sqrt(p[...,0]**2+(p[...,2]+.05)**2)-.250,ell(p,(0,.045,-.045),(.245,.250,.250)))))
        vi=np.maximum(np.abs(p[...,0])-(.215-.02*sm(.1,.25,y)),-(p[...,2]-.02));vi=np.maximum(vi,y-(.262-.55*np.abs(p[...,0])**1.6));return ss(d,vi,.02)
    attacca(F,'capelli',chioma,(-.44,-.46,-.46),(.44,.44,.36),.0092,O,ch,'pelo')
    L=[];t_=np.linspace(0,1,70)
    for s in(-1,1):
        for q in range(9):   # riccioli lunghi, dal lato del viso fin sulle spalle e sul petto
            an=.92+.24*q;y0=.10-.012*q;lu=.74 if q<4 else .60;r=.300+.13*t_**.8+.02*(q%2);gi=t_*(9+q%3)*2*np.pi/1.6+q*1.7;am=.020*sm(0,.2,t_);x=s*(np.sin(an-.10*t_*(q<4))*r)+am*np.cos(gi);z=np.cos(an-.10*t_*(q<4))*r-.03+.10*t_*(q<4)+am*np.sin(gi);L.append(tubo(np.stack([x,y0-lu*t_,z],-1)+O,(.036*(1-t_**4)+.006),9))
    F.add('riccioli',unisci(*L),ch,'pelo','testa')
    PV=[(2.05,.18,0),(1.98,.35,0),(1.86,.47,.005),(1.60,.50,.02),(1.30,.50,.04),(.95,.54,.07),(.55,.59,.10),(.12,.64,.13)]
    v,uv=veste(PV,16,seme=324,sz=.87,nv=140,nu=320,prof_p=.10);F.add('veste',v,ne,'velluto','corpo',uv)
    def zq(y):return np.interp(y,[p[0] for p in PV][::-1],[p[1] for p in PV][::-1])*.87
    g=np.random.default_rng(324)
    for s in(-1,1):   # il risvolto di pelliccia scende fino ai piedi
        y=np.linspace(2.04,.22,90);x=np.interp(y,[.22,1.30,1.75,1.98,2.04],[.085,.065,.10,.185,.19])*s;P=np.stack([x,y,np.sqrt(np.maximum(0,zq(y)**2-(x*.87)**2))+.030],-1);F.add('pelliccia_'+('s' if s<0 else 'd'),tubo(P,.066+.008*np.sin(np.arange(90)*2.2),12),pe,'pelo','corpo')
    a=np.linspace(.70,2*np.pi-.70,90);F.add('bavero',tubo(np.stack([.245*np.sin(a),2.075-.035*np.cos(a),.225*np.cos(a)],-1),.066+.007*np.sin(np.arange(90)*2.3),12),pe,'pelo','corpo')
    F.add('sotto',tubo(np.stack([.158*np.sin(u),2.105+.012*np.cos(u),.025+.158*np.cos(u)],-1),.026,10),'#efe6d6','lino','corpo')
    F.add('cintura',tubo(np.stack([.512*np.sin(u),np.full(100,1.33),.02+.512*.87*np.cos(u)],-1),.022,8),'#4a2c1a','lino','corpo')
    for s,p in zip((-1,1),(.25,.45)):braccio(F,s,(s*.355,1.88,0),(s*.54,1.48,.10),(s*.30,1.38,.44),r=(.175,.165,.140),col=ne,mat='velluto',polso=(pe,'pelo'),seme=s+324,manica=1.18,presa=p,ms=1.0,carne=ca)
    scarpe(F,'#1f1a20');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,durer=durer).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
