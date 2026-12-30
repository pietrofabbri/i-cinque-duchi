import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['tutto']+.3,fine('tutto'),[-3,4,1,9],.11)
for i in range(7):put(eff,I['casa']+.8+i*1.05,fruscio(.06,500,2600),.24)
corde(I['casa']+.3,fine('casa'),[-8,1,4,6,8],.10);corde(I['fila']+.3,fine('fila'),[1,4,8,11],.11);corde(I['firma']+.3,fine('firma'),[-8,-1,4],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
