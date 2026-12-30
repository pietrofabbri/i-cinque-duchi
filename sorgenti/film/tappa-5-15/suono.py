import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['sacchi']+.3,fine('sacchi'),[-3,4,1,9],.11)
corde(I['nastro']+.3,fine('nastro'),[1,4,8,11,6],.10);put(eff,I['nastro'],fruscio(DUR['nastro'],90,300),.12)
q=I['quadretti'];a,b=PA['cifra1']
for i in range(14):put(mus,q+a+(b-a)*(.25+.05*i),corda([14,3,11,6,13,2,10,7,12,8,11,9,11,11][i],.7),.10)
l=I['bilancia'];a,b=PA['leonora1']
for i in range(3):put(mus,l+a+(b-a)*(.34+.16*i),corda([4,8,11][i],1.6),.15)
c,d=PA['leonora2']
for i in range(12):put(eff,l+c+.2+i*.09,fruscio(.04,900,3600),.2)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,11],.16)
chiudi()
