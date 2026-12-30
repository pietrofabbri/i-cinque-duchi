import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['studio']+.3,fine('studio'),[-10,-3,-6,2,-1,-3,-5,-10],.12)
for i in range(9):put(eff,I['studio']+PA['leibniz1'][1]+.2+i*.32,fruscio(.04,900,2600),.22)
s=I['comando'];a,b=PA['leibniz2']
# la stessa nota in tre registri
for i,n in enumerate((-15,-3,9)):put(mus,s+b+.35+i*.45,corda(n,2.4),.13)
put(mus,I['newton']+PA['leibniz3'][0],corda(-9,2.6),.12);put(mus,I['newton']+PA['leibniz3'][0]+.02,corda(-10,2.6),.08)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
