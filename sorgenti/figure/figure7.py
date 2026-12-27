"""La figura nuova del film prima della tappa 1-7: Obizzo II d'Este.
Volto, cappuccio azzurro foderato di rosso, collare a pieghe con il bordo bianco, veste rossa e bastone d'oro vengono dal suo tondo in una genealogia miniata degli Este, dipinta molto dopo la sua morte.
python3 figure7.py scrive figure.pkl e volti.png con borso, paggio, obizzo nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import spezza,scarpe
def obizzo():
    F=Fig();O=V(0,2.47,.03);bl='#3d62a8';ro='#b8312f';ve='#7d2333';bi='#efe6d2'
    testa_vera(F,tuple(O),'obizzo','obizzo-genealogia.jpg','#b98d4e','#5b6a72',carne='#e9bf9f',taglio='niente',collo=.05,largo=.118,uniforme=.5,luce=.6)
    for s in(-1,1):   # sopracciglia sottili, bionde: Dante lo chiama biondo
        F.add('sop_'+('s' if s<0 else 'd'),tuple(np.add(x,O) if i==0 else x for i,x in enumerate(mesh(lambda p:cap(p,(s*.045,.082,.270),(s*.148,.086,.220),.0105,.005)+.0018*np.sin(p[...,0]*330+p[...,1]*300),(min(s*.02,s*.18),.04,.17),(max(s*.02,s*.18),.13,.31),.005))),'#8a6334','pelo','testa')
    def cuf(p):   # cappuccio alto, a punta morbida
        y=p[...,1];r=np.sqrt(p[...,0]**2+(p[...,2]+.03)**2);d=ell(p,(0,.06,-.035),(.318,.335,.325));d=su(d,ell(p,(0,.33,-.10),(.13,.16,.16)),.13);d=np.where(y<.05,np.minimum(d,r-.318-.02*np.sin(np.clip((-y)/.3,0,1)*np.pi)),d);a=np.arctan2(p[...,0],p[...,2])
        giu=ell(p,(0,-.60,-.02),(.46,.30,.39));d=su(np.maximum(d,-.40-y),giu,.09);d=np.maximum(d,-.60-y);d=d+np.where(y<-.30,.010*np.sin(y*95+1.2*np.sin(a*2)),.004*np.sin(a*5+y*11))
        ap=np.sqrt((p[...,0]/.205)**2+((y+.045)/np.where(y>-.045,.215,.26))**2)-1;ap=np.maximum(ap*.2,-(p[...,2]-.03));d=ss(d,ap,.022);return np.maximum(d,-ell(p,(0,.05,-.035),(.275,.28,.285)))
    v,t=mesh(cuf,(-.52,-.66,-.50),(.52,.56,.46),.0085);p=F.add('cappuccio',(v+O,t),bl,'lino','testa');F.p.pop('cappuccio');spezza(F,p,2.13,'cuffia','mantellina','lino')
    # fodera rossa rivoltata intorno al viso
    u=np.linspace(0,2*np.pi,110);x=.222*np.sin(u);y=np.where(np.cos(u)>0,.232,.275)*np.cos(u)-.045;z=np.sqrt(np.maximum(.004,.338**2-x**2-(np.abs(y)*.78)**2))-.018;F.add('fodera',tubo(np.stack([x,y+O[1],z+O[2]],-1),.040+.004*np.sin(u*6),12),ro,'lino','testa')
    # collare: bordo bianco a pieghe
    P=[];n=30
    for k in range(n):
        a=k/n*2*np.pi;c=V(.455*np.sin(a),1.895-.028*np.cos(a),-.0+.385*np.cos(a));P.append(palla(tuple(c),.062,9,(1.0,1.15,.75)))
    F.add('pieghe',unisci(*P),bi,'lino','corpo')
    v,uv=veste([(2.04,.20,0),(1.95,.37,0),(1.83,.445,.01),(1.6,.45,.035),(1.36,.42,.06),(1.1,.48,.10),(.6,.57,.15),(.08,.64,.19)],14,seme=41,nv=140,nu=300,sz=.86);F.add('veste',v,ve,'lino','corpo',uv)
    F.add('cintura',tubo(np.stack([.435*np.sin(u),1.36-.04*np.cos(u),.435*.88*np.cos(u)],-1),.028,8),'#c39a45','oro')
    for s in(-1,1):braccio(F,s,(s*.36,1.92,0),(s*.54,1.50,.07),(s*.40,1.28,.36),r=(.155,.15,.125),col=ve,mat='lino',polso=(bl,'lino'),seme=s+91,manica=1.3,presa=.55,ms=1.03,carne='#e0b390')
    scarpe(F,'#3a1a1d');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,obizzo=obizzo).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
