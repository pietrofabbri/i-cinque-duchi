import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['ospiti']+.3,fine('ospiti'),[1,4,6,2],.11);corde(I['studio']+.3,fine('studio'),[-8,-1,3,6],.10);corde(I['foto']+.3,fine('foto'),[-4,3,-1],.10)
q=I['cento']
for i in range(17):put(eff,q+DUR['cento']*(.10+.35*i/17),fruscio(.05,700,2800),.24)
corde(q+.3,fine('cento'),[-8,-1,4,3],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.16)
chiudi()
