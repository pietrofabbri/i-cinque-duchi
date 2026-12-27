"""Le figure nuove del film prima della tappa 2-30: un muratore e un contadino.
Senza nome: rappresentano chi ha costruito strade e mura. Volti inventati, vestiti semplici da lavoro.
python3 figure230.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, muratore, contadino nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
def lavoratore(ca,capelli,giubba,calze,grasso,naso,seme):
    vera,agg=f.testa_vera,Fig.add;NO={'reg_cop','reg_pag','reg_righe','berretto'};CO={'farsetto':giubba,'cintura':'#3a2418','coscia_s':calze,'gamba_s':calze,'coscia_d':calze,'gamba_d':calze,'scarpa_s':'#4a3222','scarpa_d':'#4a3222'}
    def viso(F,o,*a,**k):return testa(F,o,ca,capelli,eta=.55,grasso=grasso,naso=naso,occhi='#4a3020',taglio='corto',sorriso=.25)
    def add(s,nome,vt,col,mat='panno',g='corpo',uv=None):
        if 'penna' in nome or 'piuma' in nome or nome in NO:return None
        c=CO.get(nome,col)
        if isinstance(col,str) and col.lower()=='#2f7d68':c=giubba
        if isinstance(col,str) and col.lower()=='#ecbc9a':c=ca
        return agg(s,nome,vt,c,mat,g,uv)
    try:f.testa_vera=viso;Fig.add=add;F=f.paggio()
    finally:f.testa_vera=vera;Fig.add=agg
    F.piv.pop('registro',None);return F
def grembiule(F,col,seme):
    n,m=40,46;V_=[];T=[]
    for i in range(n):
        q=i/(n-1);y=1.60-.92*q;w=.26+.10*q
        for k in range(m):
            a=(k/(m-1)*2-1);V_.append([a*w,y+.02*a*a,.345+.20*q-.17*a*a+.012*np.sin(a*9+seme)*q])
    for i in range(n-1):
        for k in range(m-1):A=i*m+k;T+=[[A,A+m,A+1],[A+1,A+m,A+m+1]]
    F.add('grembiule',(np.array(V_),np.array(T)),col,'lino')
def muratore():
    """cuffia di tela, grembiule sporco di calce, cazzuola alla cintura"""
    F=lavoratore('#b97f58','#4a342a','#8a4a34','#6a5a48',.6,1.25,230);grembiule(F,'#d8cdb4',1)
    b=tornio([(-.05,.335),(.0,.345),(.10,.34),(.20,.27),(.27,.14),(.29,.001)],84,1,1.08,lambda q:.008*np.sin(9*q));v=b[0].copy();v[:,2]-=.03;F.add('cuffia',(v+V(0,2.44,-.03),b[1]),'#efe6d2','lino','testa')
    F.add('cazzuola',mesh(lambda p:ln(np.maximum(np.abs(p-V(.30,1.16,.40))-V(.075,.10,.004),0))-.012,(.16,1.0,.33),(.46,1.32,.47),.010),'#b8bcc4','oro');F.add('manico',tubo(np.stack([np.full(12,.30),np.linspace(1.28,1.44,12),np.full(12,.40)],-1),.024,10),'#7a4a2a','cuoio');return F
def contadino():
    """cappello di paglia a tesa larga, camicia chiara"""
    F=lavoratore('#c08a62','#b8b0a4','#7a8a4a','#8a7452',.2,1.05,231)
    b=tornio([(-.01,.54),(.012,.545),(.028,.50),(.035,.34),(.07,.325),(.19,.30),(.25,.22),(.27,.10),(.272,.001)],84,1,1.06,lambda q:.022*np.sin(3*q)+.008*np.sin(11*q));v=b[0].copy();v[:,2]-=.10*v[:,1];F.add('paglia',(v+V(0,2.50,-.02),b[1]),'#e0bc62','lino','testa')
    u=np.linspace(0,2*np.pi,90);F.add('nastro',tubo(np.stack([.33*np.sin(u),np.full(90,2.555),.35*np.cos(u)-.025],-1),.018,8),'#7a4a2a','lino','testa');return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,muratore=muratore,contadino=contadino).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,list(F.p) if n=='muratore' else '',round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
