import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['mattoni']+.3,fine('mattoni'),[-3,1,4,9],.11)
corde(I['foto']+.3,fine('foto'),[-8,-1,3,6,10],.10)
corde(I['nome']+.3,fine('nome'),[6,3,-1],.11)
r=I['riga'];a,b=PA['leonora0']
for i in range(8):put(mus,r+a+(b-a)*(.3+.08*i),corda([18,15,13,11,9,8,6,4][i],1.1),.12)
put(mus,r+PA['leonora1'][0],corda(4,2.6),.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,3,6,11],.16)
chiudi()
