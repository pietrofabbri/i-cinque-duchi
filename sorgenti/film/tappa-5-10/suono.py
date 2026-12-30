import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['discesa']+.3,fine('discesa'),[11,8,4,1],.11)
corde(I['palco']+.3,fine('palco'),[4,8,9,13],.10);put(eff,I['palco'],fruscio(DUR['palco'],80,260),.10)
d=I['due'];a,b=PA['lavatrice1'];c,e=PA['lavatrice2']
for i in range(7):put(mus,d+a+(b-a)*i/7,corda(16-3*i,1.2),.12)
for i in range(5):put(mus,d+c+(e-c)*i/6,corda([8,8,7,7,6][i],1.2),.12)
s=I['sere'];a,b=PA['leonora1']
for i in range(15):put(mus,s+a+(b-a)*.55*i/15,corda([4,8,11,9,6][i%5],.8),.07)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
