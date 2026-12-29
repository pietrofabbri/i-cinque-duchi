"""La figura nuova del film prima della tappa 3-27: Olympe de Gouges.
Volto, acconciatura incipriata coi riccioli sul collo e scialle bianco dal pastello di Alexander Kucharski, dipinto mentre lei era viva. La gonna azzurra e' immaginata.
python3 figure327.py scrive figure.pkl e volti.png con borso, paggio, alfonso, lucrezia, olympe nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
def olympe():
    F=Fig();O=V(0,2.40,.03);cp='#a9a6b8';az='#6d8fb8';bi='#f4f1ea';ca='#edc4aa'
    testa_vera(F,tuple(O),'olympe','olympe-kucharski.jpg',cp,'#4a3a34',carne=ca,taglio='niente',collo=.05,largo=.110,uniforme=.75,luce=.7,occhi_=1.08)
    def chi(p):   # capelli incipriati, alti e gonfi, tirati su dalla fronte
        a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];ax=np.abs(p[...,0]);d=su(ell(p,(0,.075,-.055),(.318,.315,.320)),ell(p,(0,.245,-.075),(.290,.235,.270)),.08);d=su(d,ell(p,(0,-.05,-.27),(.18,.19,.14)),.06)
        vi=np.maximum((np.sqrt((ax/.205)**2+((y+.02)/.225)**2)-1)*.2,-(p[...,2]-.03));vi=np.where(y<-.02,np.maximum(ax-.205,-(p[...,2]-.03)),vi);d=ss(d,vi,.02);d=np.maximum(d,-.16-y);d=np.maximum(d,-ell(p,(0,.035,-.045),(.232,.235,.245)));return d+.009*np.sin(a*34+y*10)+.004*np.sin(a*80+y*30)
    attacca(F,'capelli',chi,(-.40,-.32,-.46),(.40,.56,.34),.0092,O,cp,'pelo')
    L=[];w=np.linspace(0,1,50)
    for s in(-1,1):
        for k in range(3):   # i riccioli che scendono dietro le orecchie
            c=V(s*(.235+.02*k),-.13-.05*k,-.06-.05*k)+O;g=w*(4+k)*2*np.pi/2;L.append(tubo(np.stack([c[0]+s*.03*w+.022*np.cos(g),c[1]-.30*w,c[2]+.10*w*(k==0)+.022*np.sin(g)],-1),.046*(1-.5*w**3),10))
    F.add('riccioli',unisci(*L),cp,'pelo','testa')
    for s in(-1,1):attacca(F,'sop_'+('s' if s<0 else 'd'),lambda p:cap(p,(s*.044,.092,.256),(s*.138,.102,.212),.009,.004),(min(s*.02,s*.18),.06,.17),(max(s*.02,s*.18),.13,.30),.004,O,'#5a4438','pelo')
    u=np.linspace(0,2*np.pi,110)
    v,uv=veste([(2.00,.17,0),(1.92,.31,0),(1.80,.385,.0),(1.62,.375,.0),(1.46,.315,.0),(1.36,.300,.0),(1.26,.38,.04),(1.0,.58,.07),(.55,.74,.10),(.04,.84,.13)],24,seme=327,nv=150,nu=320,sz=.90);F.add('veste',v,az,'velluto','corpo',uv)
    # lo scialle bianco, a pieghe, incrociato sul petto
    for q in range(5):
        r=.225+.050*q;h=2.045-.055*q;a=np.linspace(.0,2*np.pi,120);z=np.cos(a);F.add('scialle%d'%q,tubo(np.stack([r*1.12*np.sin(a),h-.05*q*np.clip(z,0,1)-.02*np.sin(a*3+q)+.03*np.clip(-z,0,1),.01+r*.88*z],-1),.050,12),bi,'lino','corpo')
    for s in(-1,1):
        w=np.linspace(0,1,50)
        for q in range(3):F.add('lembo%d%d'%(s,q),tubo(np.stack([s*(.30-.06*q)*(1-w*1.45),1.90-.02*q-.52*w,.20+.17*np.sin(w*2.2)+.012*(s>0)],-1),.050-.012*w,10),bi if q%2==0 else '#e6e2da','lino','corpo')
    F.add('cintura',tubo(np.stack([.318*np.sin(u),1.345+0*u,.318*.92*np.cos(u)],-1),.030,8),'#b3405a','lino')
    for s in(-1,1):braccio(F,s,(s*.34,1.80,0),(s*.52,1.44,.10),(s*.28,1.28,.42),r=(.120,.115,.095),col=az,mat='velluto',polso=(bi,'lino'),seme=s+327,manica=1.05,presa=.15,ms=.90,carne=ca)
    scarpe(F,'#4a3a44');return F
if __name__=='__main__':
    import pickle,time;from figure8 import alfonso;from figure13 import lucrezia;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,alfonso=alfonso,lucrezia=lucrezia,olympe=olympe).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
