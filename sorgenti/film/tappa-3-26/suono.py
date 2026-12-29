import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La domanda sale, la risposta non arriva, poi arriva. Lo stesso motivo largo e poi stretto.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['carta'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(eff,c+.4,fruscio(a[1]-.4,900,4000),.12);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['bottega']+.4,fine('bottega'),[-10,-5,-3,2,-5],.12)
f=I['uova'];D=DUR['uova'];corde(f+.6,f+1.4,[-3,4],.14);put(mus,f+D*.30,corda(1,1.6),.14);corde(f+D*.60,f+D*.60+.8,[4,2],.14);corde(f+D*.76,fine('uova'),[-10,-5,2],.12)
f=I['schermi'];a,b=PA['lettore1'];w=b-a;corde(f+.2,f+a+w*.70,VAL,.09);corde(f+a+w*.74,f+a+w*.98,[n+12 for n in VAL],.07);corde(f+b+.8,fine('schermi'),[-5,2],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
