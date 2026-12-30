import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['chio']+.3,fine('chio'),[-10,-3,2,1,-3,-10,-3,2],.15)
for i in range(6):put(eff,I['chio']+i*(DUR['chio']/6),fruscio(1.6,120,500),.12)
s=I['verso'];a,b=PA['omero2']
# lungo, breve breve: il passo del verso
for q in(.10,.52,.80):
    for d,n in((0,-10),(.30,-3),(.45,-3)):put(mus,s+a+(b-a)*q+d,corda(n,1.4),.10)
put(mus,I['ieri']+PA['omero3'][0],corda(-3,2.6),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
