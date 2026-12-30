import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['baltimora']+.3,fine('baltimora'),[-15,-10,-7,-3,-5,-7,-10,-3],.13)
for i in range(int(DUR['baltimora']/.42)):put(eff,I['baltimora']+i*.42,fruscio(.16,300,1500),.16 if i%4==0 else .08)
s=I['domanda'];a,b=PA['douglass2']
for i in range(2):put(mus,s+a+(b-a)*(.42+.07*i),corda(-3,1.4),.11)
put(mus,s+a+(b-a)*.86,corda(-15,3.4),.14)
for i,n in enumerate((-10,-3,2)):put(mus,I['libro']+PA['douglass3'][0]+.4+i*.30,corda(n,2.8),.11)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
