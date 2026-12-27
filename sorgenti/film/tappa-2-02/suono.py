import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La corda di Pitagora: la stessa nota (2), poi un'ottava sopra (14) quando la corda e' a meta'.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['costa']
for i in range(3):put(eff,c+.1+i*3.1,fruscio(2.8,150,900),.30)
corde(c+.6,fine('costa'),[-10,-3,2,4,9,4],.12);e=PA['ercoleprimo0'][0];passi(c+1.0,c+e-.4,.42,.12)
a=I['caso'];penna(a+.2,fine('caso')-.3,.12)
for i,n in enumerate([5,-4,11,0,7,-9]):put(mus,a+.3+i*.6,corda(n,.7),.10)
z=I['zuppa'];corde(z+.4,fine('zuppa'),[-10,-3,1],.11)
s=I['sale'];put(eff,s+.2,fruscio(1.2,2500,8000),.55);put(mus,s+1.4,corda(-13,2),.16)
p=I['passi'];corde(p+.4,p+PA['pitagora1'][1],[-3,2],.12)
for i in range(3):put(mus,p+PA['pitagora1'][1]+.85+i*.9,corda([2,6,9][i],2),.17)
k=I['corda'];q=PA['pitagora2']
put(mus,k+1.0,corda(2,3),.30);put(mus,k+3.0,corda(2,3),.30);put(mus,k+q[1]-1.2,corda(2,2.4),.24);put(mus,k+q[0]+.9,corda(14,2.4),.20);put(mus,k+q[1]+.15,corda(14,3),.28)
corde(I['amici']+.4,fine('amici'),[-10,-3,2,-3],.10)
n=I['punti'];h=PA['isabella3'][0]
for i in range(9):put(mus,n+h+.4+i*(DUR['punti']-h-1.2)/9,corda([2,4,6,9][i%4],1.0),.10)
for i in range(2):put(eff,I['missione']+.1+i*3.0,fruscio(2.6,150,900),.22)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
