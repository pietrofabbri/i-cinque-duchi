import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La riga e' una nota bassa, la colonna una nota alta: scambiate, suonano al contrario.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
m=I['mantello'];corde(m+.3,m+PA['alfonso0'][1]+.2,VAL[:3],.12)
for i in range(3):put(eff,m+PA['alfonso0'][1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,m+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(m+PA['lettore0'][1]+.2,fine('mantello'),[-10,-9],.10)
corde(I['stanza']+.4,fine('stanza'),[-10,-3,-5,2,-3],.13)
t=I['tavola'];a,b=PA['lettore1'];put(mus,t+a,corda(-10,2.2),.24);put(mus,t+a+(b-a)*.33,corda(5,2.2),.20);put(mus,t+a+(b-a)*.62,corda(2,2.4),.20);corde(t+b+.6,fine('tavola'),[-10,-3],.10)
s=I['scambio'];a=PA['alfonso1'];put(mus,s+(a[0]+a[1])/2+.2,corda(5,2.0),.22);put(mus,s+a[1],corda(-10,2.0),.24);put(eff,s+PA['lettore2'][0],fruscio(1.6,300,1800),.22)
corde(I['fiume']+.3,fine('fiume'),[-3,-5,-9],.12)
corde(I['scritto']+.3,fine('scritto'),[-10,-15],.14)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
