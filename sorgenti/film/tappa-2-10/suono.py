import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Tre note fuori posto, poi le stesse tre in ordine.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['casa'];corde(c+.6,fine('casa'),[-7,-3,0,5,4,0,-3],.12);passi(c+.8,c+PA['cornelia0'][0]-.5,.42,.12)
for i in range(3):put(eff,c+.2+i*3.6,fruscio(2.6,250,1400),.10)
m=I['mescolate'];put(eff,m+.1,fruscio(.7,300,2600),.3)
def tre(t0,k,N):
    a,b=PA[k]
    for i,n in enumerate(N):put(mus,t0+a+i*(b-a)/3,corda(n,2.2),.15)
tre(m,'lettore0',[4,-3,0])
o=I['ordine'];put(eff,o+.4,fruscio(.9,300,2600),.28);tre(o,'lettore1',[-3,0,4])
n=I['indice']
for i,k in enumerate([-3,0,4]):put(mus,n+.1+i*DUR['indice']/3.4,corda(k,2.4),.15)
corde(I['figli']+.4,fine('figli'),[-7,-3,1],.11)
corde(I['missione']+.4,fine('missione'),[-7,-3,0,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[0,4,5,9],.18)
chiudi()
