import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Dieci note uguali diventano una sola, lunga.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['galleria'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['officina']+.4,fine('officina'),[-10,-5,0,-3,-10],.13)
f=I['corse'];a,b=PA['lettore1'];w=b-a
for i in range(10):put(mus,f+.3+i*.16,corda(2,.4),.08)
put(eff,f+a+w*.46,fruscio(w*.18,150,1000),.3);put(mus,f+a+w*.66,corda(2,3),.16);put(mus,f+a+w*.66,corda(-10,3),.12)
f=I['codici']
for i in range(3):put(mus,f+.6+i*1.1,corda([2,-3,-10][i],2.0),.12)
corde(I['diverse']+.3,fine('diverse'),[-3,2],.12)
f=I['allunga'];put(eff,f+.4,fruscio(1.0,150,900),.3)
for i,n in enumerate(VAL):put(mus,f+.5+i*.28,corda(n,1.6),.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
