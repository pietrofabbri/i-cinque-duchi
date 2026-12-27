import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Due corde di lunghezza diversa danno due note; a ogni taglio salgono, finche' suonano uguali (rapporti di Archita: era anche un teorico della musica).
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
a=I['vola'];corde(a+.6,fine('vola'),[-10,-3,2,4,6,4,2],.12)
for i in range(6):put(eff,a+1.6+i*.8,fruscio(.35,500,3000),.16)
c=I['corde'];x,y=PA['archita0'];put(mus,c+x+.3,corda(-10,2.6),.17);put(mus,c+x+(y-x)*.45,corda(-3,2.6),.17)
t=I['taglia'];x,y=PA['lettore0']
for i,(p,q) in enumerate([(4,-3),(4,9),(9,9)]):
    z=t+x+i*(y-x)/3;put(eff,z-.3,fruscio(.12,900,5000),.4);put(mus,z,corda(p,2.2),.13);put(mus,z+.12,corda(q,2.2),.13)
r=I['prova']
for i in range(5):put(mus,r+.6+i*.35,corda(4,1.6),.12)
for i in range(3):put(mus,r+2.8+i*.35,corda(9,1.6),.12)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
