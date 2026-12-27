import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La sala: brusio, poi risate dopo la battuta sbagliata. I numeri scattano con colpi piccoli, la tabella giusta fa salire quattro note.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.4),v)
def brusio(a,b,v=.05):
    d=b-a;x=rum(d,180,900);n=len(x);s=np.arange(n)/SR;put(eff,a,x*(.6+.25*np.sin(2*np.pi*2.7*s)*np.sin(2*np.pi*.7*s))*inv(n,.5,.6),v)
def risata(a,d,v=.05):   # molte risate piccole insieme: sbuffi di rumore a ritmo diverso
    for k in range(26):
        t0=a+rng.uniform(0,.5);p=rng.uniform(.15,.24);c=rng.uniform(300,900)
        for j in range(int((d-.5)/p)):put(eff,t0+j*p,fruscio(.11,c,c*2.6),v*(1-j*p/d)*rng.uniform(.5,1))
brusio(I['sala'],fine('sala'),.05);corde(I['sala']+.5,fine('sala'),[-9,-2,3,7,3,-2],.18)
for r in range(3):
    for i in range(12):put(eff,I['copione']+.55+r*.35+i*.05,tonfo(.06),.09)
corde(I['copione']+.4,fine('copione'),[-14,-13,-10],.15)
brusio(I['palco'],fine('palco'),.03);passi(I['palco'],I['palco']+.9,.45,.12);corde(I['palco']+.2,fine('palco'),[-2,3,10],.17)
risata(I['palco']+PA['borso0'][1]+.05,1.6,.06);risata(I['ridono'],2.6,.06);brusio(I['ridono'],fine('ridono'),.05)
corde(I['rana']+.4,fine('rana'),[-9,-6,-2,-7],.15);corde(I['tabella']+.1,I['tabella']+.8,[-9],.16)
for j,n in enumerate((3,7,10,15)):put(mus,I['tabella']+.95+j*.38,corda(n,2.2),.20)
corde(I['tabella']+3.0,fine('tabella'),[-2,3,7],.14)
melma(I['palchetto']+.3,I['palchetto']+3.6,.10);corde(I['palchetto']+.3,fine('palchetto'),[-14,-13,-14,-9,-7],.16);brusio(I['palchetto'],I['palchetto']+PA['foschini3'][1],.03)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3,7],.20)
chiudi()
