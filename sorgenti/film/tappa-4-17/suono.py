import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['vasca']+.3,fine('vasca'),[-10,-9,-3,2,-3,-9,-10,-3],.13)
for i in range(7):put(eff,I['vasca']+i*(DUR['vasca']/7),fruscio(1.3,300,1400),.10)
s=I['riga'];a,b=PA['ambedkar2']
for q,N in((.0,(-10,-3)),(.36,(-9,-15)),(.84,(-10,-3,2))):
    for j,n in enumerate(N):put(mus,s+a+(b-a)*q+j*.06,corda(n,2.2),.11)
put(eff,s+a+(b-a)*.90,fruscio(.35,900,3800),.4)
put(mus,I['legge']+PA['ambedkar3'][0],corda(-10,3.0),.13)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
