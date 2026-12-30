import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['calicut']+.3,fine('calicut'),[-10,-9,-5,-3,-5,-9,-10,2],.14)
for i in range(6):put(eff,I['calicut']+i*(DUR['calicut']/6),fruscio(1.8,120,520),.12)
s=I['unire'];a,b=PA['vasco2']
for q in(.22,.30):put(eff,s+a+(b-a)*q,fruscio(.22,900,3600),.28)
for i,n in enumerate((-10,-3)):put(mus,s+a+(b-a)*(.12+.12*i),corda(n,2.0),.11)
for i,n in enumerate((-10,-3,2)):put(mus,s+a+(b-a)*.78+i*.10,corda(n,2.6),.11)
put(mus,I['pilota']+PA['vasco3'][0],corda(-15,3.2),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
