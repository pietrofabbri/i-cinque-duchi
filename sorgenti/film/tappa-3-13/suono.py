import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Un accordo di cinque note si scioglie in pezzi e si ricompone.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['aggiusta'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['cavallo']+.4,fine('cavallo'),[-15,-10,-3,0,-5,-10],.14);corde(I['bronzo']+.3,fine('bronzo'),[-15,-10],.13)
f=I['pezzi'];a,b=PA['leonardo1'];C=[-10,-5,-1,2,7]
for n in C:put(mus,f+.2,corda(n,2.2),.08)
for i,n in enumerate(C):put(mus,f+a+.5+i*(b-a)*.09,corda(n,1.6),.12)
put(eff,f+a+.5,fruscio(.7,150,900),.3);put(mus,f+b+.8,corda(0,1.2),.12);put(mus,f+b+1.7,corda(-1,1.6),.12)
put(eff,f+b+2.2,fruscio(1.0,150,900),.28)
for i,n in enumerate(C):put(mus,fine('pezzi')-1.3+i*.03,corda(n,2.6),.11)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
