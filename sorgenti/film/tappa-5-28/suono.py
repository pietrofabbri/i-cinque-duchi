import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['parole']+.3,fine('parole'),[1,3,6,8,2],.11);corde(I['farmacia']+.3,fine('farmacia'),[1,4,8,11],.10);corde(I['manca']+.3,fine('manca'),[-8,-4,-1],.10)
q=I['dopo'];a,b=PA['leonora0']
for i in range(3):put(mus,q+a+(b-a)*(.12+.1*i),corda([8,4,1][i],1.4),.14)
corde(I['firma']+.3,fine('firma'),[-8,-1,4],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,13],.16)
chiudi()
