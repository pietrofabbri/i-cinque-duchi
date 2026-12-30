import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['corsia']+.3,fine('corsia'),[-12,-5,-8,-3,-12],.13);put(eff,I['corsia']+.4,fruscio(2.4,120,500),.14)
s=I['spicchi'];a,b=PA['nightingale2'];e=PA['nightingale3']
for i in range(12):put(mus,s+a+(b-a)*(.05+.06*i),corda([-12,-10,-8,-7,-5,-3,-5,-1,0,2,0,-3][i],1.6),.09)
put(mus,s+e[1]+.7,corda(-15,3.6),.15)
put(mus,I['nomi']+PA['nightingale4'][0],corda(-15,3.8),.15)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
