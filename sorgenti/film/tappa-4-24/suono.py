import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['nanchino']+.3,fine('nanchino'),[-10,-8,-5,-3,-5,-8,-10,-15],.14)
for i in range(6):put(eff,I['nanchino']+i*(DUR['nanchino']/6),fruscio(1.8,120,520),.11)
s=I['colonne'];a,b=PA['zhenghe2']
for i in range(3):put(mus,s+a+(b-a)*(.16+.10*i),corda([-10,-5,-3][i],1.6),.11)
put(mus,s+a+(b-a)*.84,corda(2,2.8),.13);put(eff,s+a+(b-a)*.80,fruscio(.35,900,3800),.3)
put(mus,I['ordine']+PA['zhenghe3'][0],corda(-15,3.6),.15)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
