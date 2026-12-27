import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Ogni luce ha la sua nota; due luci insieme fanno un accordo. L'ultima Sibilla resta senza parole: solo due corde basse.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.4),v)
passi(I['cortile']+.1,I['cortile']+3.6,.42,.10);corde(I['cortile']+.4,fine('cortile'),[-7,0,5,9,5,2],.17)
corde(I['grigie']+.2,fine('grigie'),[-10,-7,-3,-10,-7],.14)
s=I['luci']
for i,n in enumerate((-7,-3,0)):put(mus,s+.2+i*.3,corda(n,3.0),.20)
for n in(5,9,12):put(mus,s+2.3,corda(n,2.8),.12)
corde(s+3.4,fine('luci'),[9,5],.12)
s=I['giallo'];put(mus,s+.1,corda(-7,2.0),.16);put(mus,s+.5,corda(-3,2.0),.16)
for n in(-7,-3,5,9):put(mus,s+1.1,corda(n,2.6),.15)
corde(I['conto']+.3,fine('conto'),[2,5,9,5,2],.14)
s=I['dito']
for n in(0,5,10):put(mus,s+.65,corda(n,2.4),.14)
put(mus,s+2.0,corda(-14,3.0),.22);put(mus,s+3.1,corda(-13,3.0),.20)
for k in range(3):put(eff,I['monaca']-.75+k*.2,tonfo(.09),.28)
corde(I['monaca']+.6,fine('monaca'),[-7,-4,0,-5,-7],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-7,0,5,9],.20)
chiudi()
