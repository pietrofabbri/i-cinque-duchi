import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Quattro note contate e tre lasciate fuori; alla fine si sentono tutte e sette.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
f=I['foro'];corde(f+.6,fine('foro'),[-10,-3,-1,2,-1,-3],.12);passi(f+.6,f+PA['catone0'][0]-.4,.42,.12)
for i in range(3):put(eff,f+.2+i*3.2,fruscio(2.6,250,1400),.12)
c=I['conta'];a,b=PA['lettore0']
for i,n in enumerate([-3,-1,2,4]):put(mus,c+a+i*(b-a)*.62/4,corda(n,2.0),.15)
for i,n in enumerate([5,7,9]):put(mus,c+PA['isabella0'][0]+i*.25,corda(n,2.4),.14)
r=I['regola'];put(eff,r+.2,fruscio(.5,150,900),.3);corde(r+.4,r+DUR['regola']*.5,[-10,-5,-3],.11);put(eff,r+DUR['regola']*.52,fruscio(.4,150,900),.35);corde(r+DUR['regola']*.55,fine('regola'),[-3,-1,2],.12)
n=I['noi'];put(mus,n+PA['lettore1'][0],corda(-8,2),.18);put(mus,n+PA['isabella1'][0],corda(9,2.2),.15)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35)
for i,n in enumerate([-3,-1,2,4,5,7,9]):put(mus,I['titolo']+.5+i*.3,corda(n,2.6),.15)
chiudi()
