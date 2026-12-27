import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Un giro di quattro note che si ripete, un solco dopo l'altro. Quando il Lettore non si ferma, il giro corre e stona.
fine=lambda n:I[n]+DUR[n]
G=[-10,-3,2,-3]
def giro(t0,t1,passo,v=.13,su=0):
    i=0
    while t0+i*passo<t1-.2:put(mus,t0+i*passo,corda(G[i%4]+su*(i//4),1.8),v);i+=1
c=I['campo'];giro(c+.6,fine('campo'),1.15)
for i in range(3):put(eff,c+.3+i*2.7,fruscio(2.6,120,700),.26)
s=I['solchi'];giro(s+.4,fine('solchi'),.62,.14)
for i in range(9):put(eff,s+.6+i*(DUR['solchi']-1.2)/9,fruscio(.4,150,900),.22)
put(mus,I['ordine']+.3,corda(-10,2),.13)
r=I['strada'];giro(r+.1,fine('strada'),.34,.13,1)
for i in range(int(DUR['strada']*2.6)):put(eff,r+i/2.6,fruscio(.3,200,1300),.24)
b=I['basta'];put(mus,b+PA['ercoleprimo1'][1]+.05,corda(-15,2.5),.22)
k=I['ciclo'];giro(k+.3,k+DUR['ciclo']*.5,.62,.13);put(mus,k+DUR['ciclo']*.5+.4,corda(2,3),.22)
giro(I['casa']+.4,fine('casa'),1.3,.10)
giro(I['missione']+.4,fine('missione'),1.2,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35)
for i,n in enumerate([2,4,6,9]):put(mus,I['titolo']+.6+i*.5,corda(n,2.6),.18)
chiudi()
