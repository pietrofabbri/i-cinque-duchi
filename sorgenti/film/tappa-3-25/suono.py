import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Le stesse quattro note con tre vestiti: piane, svelte, larghe.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['vestito'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['bottega']+.4,fine('bottega'),[-10,-5,-3,2,-8,-3,2,-5],.12)
f=I['stile'];a,b=PA['lettore1'];w=b-a
corde(f+a,f+a+w*.55,VAL,.08);put(eff,f+a+w*.58,fruscio(.35,400,2600),.35);corde(f+a+w*.66,f+a+w*.95,[n+12 for n in VAL],.06);put(eff,f+b+.5,fruscio(.4,300,2000),.35);corde(f+b+.9,fine('stile'),VAL,.13)
f=I['rosso'];put(mus,f+.3,corda(1,1.6),.14);put(mus,f+PA['lucrezia1'][1]+.2,corda(2,2.0),.13)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
