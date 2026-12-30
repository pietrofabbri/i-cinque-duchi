import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['ministero']+.3,fine('ministero'),[-13,-6,-9,-1,-13],.13)
for i in range(16):put(eff,I['ministero']+.5+i*.23,fruscio(.05,1500,5000),.10)
s=I['frase'];a,b=PA['orwell2'];e=PA['orwell3']
for q in(.0,.3,.6):put(mus,s+a+(b-a)*q,corda(-6,1.8),.10)
put(mus,s+e[0]+.3,corda(-13,3.4),.17);put(eff,s+e[1]-.2,fruscio(.6,200,2600),.35)
put(mus,I['riparo']+.4,corda(-1,2.4),.13);put(mus,I['riparo']+1.0,corda(3,2.4),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
