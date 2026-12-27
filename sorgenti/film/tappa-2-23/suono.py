import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La frase del pane e' un motivo di quattro note; nella copia sbagliata la terza cambia, e da li' in poi resta cambiata.
fine=lambda n:I[n]+DUR[n]
G,S=[2,4,6,9],[2,4,5,9]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['scrittorio']+.6,fine('scrittorio'),[-10,-3]+G,.13)
for q,k,N in(('primo','copista0',G),('secondo','monaco0',S)):
    a,b=PA[k];z=I[q]+a;corde(z,z+(b-a),N,.12)
    for i in range(int((b-a)*.82/.24)):put(eff,z+i*.24,fruscio(.13,2200,6500),.09)
for i,N in enumerate([G,S,S,S]):corde(I['confronto']+.2+i*1.1,I['confronto']+1.2+i*1.1,N,.09)
corde(I['confronto']+5.4,fine('confronto'),[-3,2,4],.11)
corde(I['firma']+.4,fine('firma'),[-8,-1,4],.12);corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
