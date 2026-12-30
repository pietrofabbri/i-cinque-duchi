import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3,2,-3],.11)
put(eff,I['cassetto']+.1,fruscio(.9,90,700),.40);a,b=PA['renata1']
for q,n in((.0,-10),(.30,-7),(.55,-3)):put(mus,I['cassetto']+a+(b-a)*q,corda(n,2.8),.14)
put(mus,I['inventa']+PA['renata2'][0],corda(-15,3.6),.14)
corde(I['registro']+.3,fine('registro')-.6,[-10,-3,-8,-3],.09)
corde(I['nave']+.2,I['nave']+PA['renata3'][0],NAV+[2,6],.13);put(mus,I['nave']+PA['renata3'][1]+.1,corda(-22,5.0),.24)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+3.0,[-10,-3,2,6,9,14],.17)
chiudi()
