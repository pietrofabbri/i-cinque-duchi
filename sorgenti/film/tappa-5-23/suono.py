import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['buio']+.3,fine('buio'),[-8,-4,-1,1],.11)
put(eff,I['cubo'],fruscio(DUR['cubo'],90,260),.12);corde(I['cubo']+.3,fine('cubo'),[1,4,8,11],.10);put(eff,I['notte'],fruscio(DUR['notte'],90,260),.12);corde(I['notte']+.3,fine('notte'),[-4,1,4],.10)
q=I['fogli'];a,b=PA['leonora0'];w=b-a
for n,s in [(1,.02),(8,.2),(1,.36),(-3,.54)]:put(mus,q+a+w*s,corda(n,1.6),.14)
corde(I['firma']+.3,fine('firma'),[-8,-1,4],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
