import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Le note scendono un cerchio alla volta; nel settimo ne partono tre piu' piccole.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
p=I['piazza'];corde(p+.6,fine('piazza'),[-10,-3,2,4,5,2,-1,-3],.12);passi(p+.8,p+PA['ercoleprimo0'][0]-.4,.42,.12)
for i in range(4):put(eff,p+.2+i*3.2,fruscio(2.6,250,1400),.10)
c=I['cerchi'];a,b=PA['lettore0'];d=a+(b-a)*.22
for i,n in enumerate([9,7,5,4,2,0,-1]):put(mus,c+d+i*(b-d)/7,corda(n,2.0),.14)
put(mus,c+PA['lettore1'][0],corda(-3,2.2),.16);put(mus,c+PA['lettore1'][0]+.5,corda(4,2.2),.16)
y=I['ciclo'];q=(DUR['ciclo']-.9)/6
for i,n in enumerate([0,-1,2,4,-3,-5]):put(mus,y+.4+i*q,corda(n,2.0),.15)
corde(I['famiglia']+.4,fine('famiglia'),[-10,-3,1,-3],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
