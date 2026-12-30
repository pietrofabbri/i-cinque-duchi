import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['orto']+.3,fine('orto'),[-8,-3,1,4,2],.11)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[1,4,9,8],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['bottega']+.3,fine('bottega'),[-3,4,6,9,11],.11)
for k in(.2,1.1,2.0):put(eff,I['bottega']+k,fruscio(.55,1200,4200),.09)
m=I['meta'];a,b=PA['popper1'];w=(b+.9-a)/6
for i,n in enumerate((-8,16,4,13,9,8)):put(mus,m+a+w*i+.35,corda(n,2.2),.15)
corde(I['torto']+.3,fine('torto'),[-3,1,4],.12)
corde(I['buca']+.2,fine('buca'),[4,8,9,4],.11);put(eff,I['buca']+.3,fruscio(.5,200,900),.2)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,9,13],.16)
chiudi()
