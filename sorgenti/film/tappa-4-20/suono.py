import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
for k in range(3):put(eff,I['porta']+.10+k*.22,fruscio(.07,140,700),.8)
corde(I['strada']+.3,fine('strada'),[-10,-3,-5,2,-3,-10,-12,-10],.13)
for i in range(6):put(eff,I['strada']+i*(DUR['strada']/6),fruscio(1.7,200,900),.09)
s=I['foglio'];a,b=PA['censore2']
for q in(.10,.36,.60):put(eff,s+a+(b-a)*q,fruscio(.30,900,3800),.30);put(mus,s+a+(b-a)*q,corda(-10,1.6),.09)
put(mus,s+a+(b-a)*.80,corda(-12,3.0),.12)
put(mus,I['fuori']+PA['censore3'][0],corda(-15,3.2),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
