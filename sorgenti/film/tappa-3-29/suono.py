import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Tre note chiare per le tre regole; il libro proibito ha passi di velluto e una nota bassa.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['mia'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['campo']+.4,fine('campo'),[-10,-5,-3,2,-7,-3,-5,-10],.12)
f=I['licenza'];a,b=PA['lettore1'];w=b-a
for u,n in((.56,-3),(.68,2),(.85,6)):put(mus,f+a+w*u,corda(n,2.4),.13)
f=I['proibito'];D=DUR['proibito'];corde(f+.5,fine('proibito'),[-15,-14,-10,-11],.12)
for i in range(3):put(eff,f+.9+(D-1.6)*(i+.35)/3,fruscio(.5,300,1800),.22)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
