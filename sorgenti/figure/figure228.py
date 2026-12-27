"""La figura nuova del film prima della tappa 2-28: il corriere.
Senza nome: rappresenta tutti i messaggeri. Volto inventato; corporatura e giubba vengono dalla figura del paggio, con colori suoi, cappello da viaggio e borsa.
python3 figure228.py scrive figure.pkl e volti.png con borso, paggio, ercole1, isabella, corriere nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
def corriere():
    vera,agg=f.testa_vera,Fig.add;NO={'reg_cop','reg_pag','reg_righe','berretto'};CO={'farsetto':'#b8783a','cintura':'#3a2418','coscia_s':'#4a5a72','gamba_s':'#5a3a26','coscia_d':'#4a5a72','gamba_d':'#5a3a26','scarpa_s':'#3a2418','scarpa_d':'#3a2418'};ca='#c98f66'
    def viso(F,o,*a,**k):return testa(F,o,ca,'#2a1e1a',eta=.25,grasso=.35,naso=1.15,occhi='#4a3020',taglio='corto',sorriso=.4)
    def add(s,nome,vt,col,mat='panno',g='corpo',uv=None):
        if 'penna' in nome or 'piuma' in nome or nome in NO:return None
        c=CO.get(nome,col)
        if isinstance(col,str) and col.lower()=='#2f7d68':c='#b8783a'
        if isinstance(col,str) and col.lower()=='#ecbc9a':c=ca
        return agg(s,nome,vt,c,mat,g,uv)
    try:f.testa_vera=viso;Fig.add=add;F=f.paggio()
    finally:f.testa_vera=vera;Fig.add=agg
    F.piv.pop('registro',None)
    u=np.linspace(0,2*np.pi,90);b=tornio([(-.01,.47),(.012,.475),(.028,.44),(.035,.33),(.07,.318),(.17,.30),(.235,.24),(.26,.12),(.262,.001)],84,1,1.06,lambda q:.02*np.sin(3*q)+.008*np.sin(7*q));v=b[0].copy();v[:,2]-=.10*v[:,1]
    F.add('cappello',(v+V(0,2.50,-.02),b[1]),'#4f3a2a','cuoio','testa');F.add('nastro',tubo(np.stack([.325*np.sin(u),np.full(90,2.555),.345*np.cos(u)-.025],-1),.018,8),'#b5302a','lino','testa')
    # mantellina corta e borsa a tracolla
    v,uv=veste([(2.05,.15,0),(1.98,.29,0),(1.86,.40,.02),(1.70,.45,.05),(1.58,.47,.07)],12,seme=228,sz=.90,nv=60,nu=240);F.add('mantellina',v,'#4a5a72','lino','corpo',uv)
    t=np.linspace(0,1,40)[:,None];A,B=V(.26,1.92,.27),V(-.36,1.22,.30);C=A+(B-A)*t;C[:,2]+=.20*np.sin(np.pi*t[:,0]);F.add('tracolla',tubo(C,.024,8),'#5a3a22','cuoio')
    F.add('borsa',mesh(lambda p:ln(np.maximum(np.abs(p-V(-.43,1.05,.26))-V(.15,.13,.045),0))-.035,(-.70,.82,.10),(-.18,1.28,.44),.014),'#7a4a2a','cuoio');F.add('patta',mesh(lambda p:ln(np.maximum(np.abs(p-V(-.43,1.12,.315))-V(.15,.07,.02),0))-.03,(-.70,.95,.2),(-.18,1.28,.44),.013),'#653a20','cuoio');F.add('fibbia_b',palla((-.43,1.04,.375),.026,10),'#d9a441','oro')
    return F
if __name__=='__main__':
    import pickle,time;from figure21 import ercole1;from figure201 import isabella;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,ercole1=ercole1,isabella=isabella,corriere=corriere).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,list(F.p) if n=='corriere' else '',round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
