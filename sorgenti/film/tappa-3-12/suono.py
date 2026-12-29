import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La virgola di troppo sposta la melodia di un posto.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['dietro'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.1,fruscio(.5,120,700),.35)
corde(I['palatina']+.4,fine('palatina'),[-10,-3,-10,-5,0,-5],.13)
f=I['virgola'];a,b=PA['lettore1'];w=b-a
for i,n in enumerate(VAL):put(mus,f+a+w*.08*i,corda(n,1.8),.12)
put(eff,f+a+w*.60,fruscio(.12,300,1800),.4);put(eff,f+a+w*.74,fruscio(.8,150,900),.35)
for i,n in enumerate([-10,None,-5,-3]):
    if n is not None:put(mus,f+a+w*(.76+.07*i),corda(n+1 if i>1 else n,1.8),.12)
corde(I['vescovi']+.3,fine('vescovi'),[-3,2,5],.12);corde(I['virgolette']+.4,fine('virgolette'),[-10,-5,-3,2,5],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
