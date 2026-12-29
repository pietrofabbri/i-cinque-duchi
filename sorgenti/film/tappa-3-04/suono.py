import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Ogni sacco ha una nota: il piu' grande la piu' bassa. Alla fine le quattro note sono in ordine.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['cavallo'];corde(c+.3,c+PA['alfonso0'][1]+.2,VAL[:3],.12)
for i in range(3):put(eff,c+PA['alfonso0'][1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(c+PA['lettore0'][1]+.2,fine('cavallo'),[-10,-9],.10)
p=I['piazza'];corde(p+.4,fine('piazza'),[-10,-3,2,-3,4],.12)
for i in range(4):put(eff,p+.8+i*3.3,fruscio(.7,180,900),.22)
s=I['sacchi'];G=(DUR['sacchi']-2.2)/3;NO={500:-10,300:-5,200:-3,100:2}
for g,(L,m) in enumerate([([200,500,100,300],500),([200,100,300],300),([100,200],200)]):
    for i,x in enumerate(L):put(mus,s+1.2+g*G+.42*G*i/len(L),corda(NO[x],.8),.09)
    put(mus,s+1.2+g*G+.45*G,corda(NO[m],2.0),.20);put(eff,s+1.2+g*G+.9*G,fruscio(.18,90,500),.5)
for i,x in enumerate([-10,-5,-3,2]):put(mus,fine('sacchi')-.95+i*.2,corda(x,1.6),.15)
corde(I['fondo']+.3,fine('fondo'),[-10,-5,2],.12)
corde(I['pesare']+.3,fine('pesare'),[-3,-9,-10],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
