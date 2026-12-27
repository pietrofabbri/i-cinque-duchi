import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Un motivo di quattro note suonato al contrario, come la scrittura di Leonardo; allo specchio torna dritto.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['castello'];corde(c+.6,fine('castello'),[9,5,2,-3,9,5,2,-3],.12);passi(c+1.0,c+PA['leonardo0'][0]-.4,.42,.12)
for i in range(3):put(eff,c+.2+i*3.4,fruscio(2.6,300,1600),.12)
s=I['specchio'];put(eff,s+.8,fruscio(.7,300,2500),.25);corde(s+1.6,s+3.0,[-3,2,5,9],.16)
e=I['esegui'];put(mus,e+PA['lettore0'][0],corda(-8,2),.18)
l=I['lingua'];a,b=PA['isabella1'];penna(l+a,l+b,.14);put(mus,l+PA['lettore1'][0],corda(-8,2),.18);put(eff,l+PA['lettore1'][1]+.7,fruscio(.3,150,900),.35);penna(l+PA['isabella2'][1],l+PA['isabella2'][1]+.5,.18)
for i,n in enumerate([-3,2,5,9]):put(mus,l+PA['lettore2'][0]+i*.16,corda(n,2.2),.17)
corde(I['regola']+.4,fine('regola'),[-10,-3,2,-3],.10)
corde(I['padre']+.4,fine('padre'),[-10,-3,1],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
