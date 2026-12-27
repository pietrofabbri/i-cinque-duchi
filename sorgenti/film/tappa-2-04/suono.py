import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Ogni ordine ha la sua nota, in fila; quello che sta piu' a destra ha una nota piu' alta, a parte.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['vivario']
for i in range(4):put(eff,c+.1+i*2.6,fruscio(2.6,300,1500),.14)
corde(c+.6,fine('vivario'),[-10,-3,2,-5,-10,-3],.12);passi(c+1.0,c+PA['ercoleprimo0'][0]-.4,.42,.12)
r=I['righe'];a,b=PA['cassiodoro1']
for q,n in((0,2),(.24,4),(.44,5),(.66,12),(.82,9)):put(mus,r+a+q*(b-a),corda(n,1.8),.17)
penna(r+a,r+b,.12)
d=I['destra'];put(mus,d+PA['isabella0'][0]+.2,corda(12,2),.14);put(mus,d+PA['cassiodoro2'][0]+.2,corda(5,2),.14);corde(d+PA['cassiodoro2'][1]+.4,fine('destra'),[-10,-3],.11)
k=I['copia'];penna(k+.1,fine('copia'),.18);corde(k+.3,fine('copia'),[2,4],.10)
e=I['errore'];put(eff,e+.2,fruscio(.5,200,1200),.35);put(mus,e+.85,corda(-11,2),.18);penna(e+PA['lettore1'][0],e+PA['lettore1'][1]+.4,.20);put(mus,e+PA['lettore1'][1]+.4,corda(12,2),.16)
corde(I['manica']+.3,fine('manica'),[-7,-10],.12)
corde(I['libro']+.4,fine('libro'),[-10,-3,1,-5],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
