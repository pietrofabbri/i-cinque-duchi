import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Fonderia: un fuoco basso sotto tutto. Le otto caselle salgono di nota in nota, poi scendono una alla volta fino a zero.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def fuoco(a,b):d=b-a;x=rum(d,60,420);n=len(x);s=np.arange(n)/SR;put(eff,a,x*(.7+.3*np.sin(2*np.pi*.8*s)*np.sin(2*np.pi*.31*s))*inv(n,.5,.5),.05)
corde(I['castello']+.5,fine('castello'),[-9,-2,3,-4,1],.18);passi(I['castello']+.3,fine('castello')-.2,.49,.09)
fuoco(I['cannone'],fine('litigio'));corde(I['cannone']+.5,fine('cannone'),[-14,-7,-2,-7],.17);corde(I['cassa']+.4,fine('cassa'),[-9,-5,-2],.15)
SC=[-9,-7,-5,-4,-2,0,2,3]
melma(I['entra']+.1,I['entra']+4.1,.16)
for j,n in enumerate(SC):put(mus,I['entra']+1.38+j*.38,corda(n,1.6),.20);put(eff,I['entra']+1.38+j*.38,tonfo(.12),.25)
corde(I['goccia']+.4,fine('goccia'),[-14,-13,-14],.15)
for j,n in enumerate(SC[::-1]):put(mus,I['zero']+1.1+j*.30,corda(n,1.2),.20);put(eff,I['zero']+1.1+j*.30,tonfo(.10),.22)
put(eff,I['scoppia']+.02,rum(.55,40,200)*np.linspace(0,1,len(rum(.55,40,200))),.22);put(eff,I['scoppia']+.55,tonfo(1.0),1.0);put(eff,I['scoppia']+.55,fruscio(.7,200,3000),.40);melma(I['scoppia']+.7,I['scoppia']+2.6,.20);put(eff,I['scoppia']+1.75,tonfo(.5),.5)
corde(I['litigio']+.4,fine('litigio'),[-9,-6,-9,-4],.15);corde(I['finestra']+.4,fine('finestra'),[3,7,10,7,2],.17);melma(I['finestra']+.2,I['finestra']+DUR['finestra']*.6,.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3,7],.20)
chiudi()
