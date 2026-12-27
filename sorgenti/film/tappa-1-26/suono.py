import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Aria aperta, passi sulla ghiaia. I conti hanno un ticchettio; quando il totale torna, due note chiare.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
p=I['porta'];corde(p+.4,fine('porta'),[-13,-8,-4,-1,-6],.13);passi(p+.4,p+PA['natta0'][0]-.8,.50)
q=I['tabella'];a,b=PA['natta1'];penna(q+.3,q+1.4,.10);corde(q+.3,fine('tabella'),[-8,-6,-4,-8],.12);put(mus,q+a+(b-a)*.6,corda(4,2.6),.18);put(mus,q+a+(b-a)*.6+.18,corda(8,2.6),.18);put(eff,q+PA['natta2'][0],fruscio(.8,150,900),.24)
m=I['aiuto'];melma(m+.2,m+1.6,.14);corde(m+.4,fine('aiuto'),[-8,-4,-1],.13)
f=I['formula'];penna(f+2.6,f+4.0,.10);put(eff,f+8.2,goccia(.5),.5);put(mus,f+9.0,corda(8,2.6),.18);corde(f+.4,fine('formula'),[-8,-4,-1,-6,-3,1,-4],.12)
corde(I['missione']+.3,fine('missione'),[-13,-8,-4,-1],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
