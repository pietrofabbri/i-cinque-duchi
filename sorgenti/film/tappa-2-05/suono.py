import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La casella tiene una nota sola: quando ne arriva una nuova, quella di prima si spegne.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['via']
for i in range(4):put(eff,c+.1+i*2.6,fruscio(2.6,300,1600),.13)
corde(c+.6,fine('via'),[-10,-3,2,-5,-10,-3],.12);passi(c+1.0,c+PA['appio0'][0]-.4,.42,.14)
corde(I['conta']+.3,fine('conta'),[-10,-3],.11)
k=I['casella'];a,b=PA['appio1'];put(mus,k+a+.9*(b-a),corda(2,3),.24);put(eff,k+a+.9*(b-a),fruscio(.15,100,500),.45)
r=I['tre'];b=PA['ercoleprimo1'][1];put(eff,r+b-.4,fruscio(.6,200,1500),.35);put(mus,r+b+.1,corda(-5,2),.24);put(eff,r+b+.8,fruscio(.4,800,5000),.30)
corde(I['sparite']+.3,fine('sparite'),[-5,-9,-10],.11)
n=I['nome'];D=DUR['nome']
for i,q in enumerate((2,-5,7,12)):put(mus,n+i*D/4+.3,corda(q,1.6),.18)
s=I['somma'];a,b=PA['isabella1'];put(mus,s+a+.28*(b-a),corda(2,2),.20);put(mus,s+b,corda(7,1.5),.18);put(mus,s+PA['ercoleprimo3'][0],corda(14,3),.24)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
