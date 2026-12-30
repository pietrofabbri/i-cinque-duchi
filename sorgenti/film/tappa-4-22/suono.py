import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['stele']+.3,fine('stele'),[-15,-14,-10,-8,-10,-14,-15,-10],.12)
for i in range(5):put(eff,I['stele']+PA['hammurabi1'][1]+.4+i*.5,fruscio(.06,1400,4200),.32)
s=I['copie'];a,b=PA['hammurabi2']
for i in range(4):put(mus,s+a+(b-a)*(.18+.07*i),corda(-10,1.2),.10)
put(mus,s+a+(b-a)*.62,corda(-3,2.4),.12);put(eff,s+a+(b-a)*.60,fruscio(.4,900,3800),.32)
put(mus,I['uguale']+PA['hammurabi3'][0],corda(-15,3.4),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
