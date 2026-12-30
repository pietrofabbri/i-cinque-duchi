import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['zuppa']+.3,fine('zuppa'),[-3,1,4,6],.11);corde(I['muro']+.3,fine('muro'),[-8,-1,4,8,11],.10)
for i in range(12):put(eff,I['gira']+.3+i*DUR['gira']/13,fruscio(.05,900,3600),.18)
corde(I['gira']+.3,fine('gira'),[3,4,6,8],.10)
q=I['sale'];a,b=PA['leonora1']
for i in range(6):put(mus,q+a+(b-a)*.82*(i+.2)/6,corda([13,10,8,6,5,4][i],1.4),.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
