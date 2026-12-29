import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Qui il tema e' di Josquin: re ut re ut re fa mi re, dalle vocali di Hercules dux Ferrarie.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2];JOS=[-7,-9,-7,-9,-7,-4,-5,-7]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['liuto'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.12)
put(mus,c+b[1]+.35,corda(-1,.7),.20);put(mus,c+b[1]+.40,corda(0,.7),.20);put(eff,c+b[1]+.8,fruscio(.8,120,600),.35)
corde(I['cappella']+.4,fine('cappella'),[-7,0,-9,-2,-7],.11)
f=I['vocali']
for i,n in enumerate(JOS):put(mus,f+.9+i*.55,corda(n+12,2.0),.20);put(mus,f+.9+i*.55,corda(n,2.0),.10)
f=I['misure'];a,b=PA['lettore1'];w=b-a
for i in range(11):put(mus,f+a+w*(.20+.035*i),corda([0,4,7,5,2,-1,-4,-3,0,2,0][i],.6),.08)
for i in range(18):put(mus,f+b+.7+i*.105,corda([0,2,4,5,7,5,4,2,0][i%9],.35),.06)
corde(f+b+3.0,fine('misure'),[-7,0],.10)
for i,n in enumerate(JOS):put(mus,I['missione']+.4+i*.7,corda(n,2.2),.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
