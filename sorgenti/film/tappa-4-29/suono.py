import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['laboratorio']+.3,fine('laboratorio'),[-10,-3,0,2,-3,-10],.13)
for i,q in enumerate((.6,.9,1.5,1.7,2.4,3.3,3.5,4.4,5.0,5.2)):put(eff,I['laboratorio']+q,fruscio(.03,2500,7000),.13)
s=I['cassetti'];a,b=PA['curie2']
for q,n in((.05,-10),(.40,-3),(.75,2)):put(mus,s+a+(b-a)*q,corda(n,2.2),.12)
put(mus,I['chi']+PA['curie3'][0],corda(-15,3.6),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
