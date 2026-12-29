import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Una scala che si apre per lasciar entrare una nota nuova; per Lucrezia la nota resta fuori.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['stivali'];a=PA['alfonso0']
for i in range(2):put(eff,c+a[0]+.17+i*.70,fruscio(.08,90,500),.5)
corde(c+.3,c+a[1]+.2,VAL[:3],.12)
for i in range(3):put(eff,c+a[1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(c+PA['lettore0'][1]+.2,fine('stivali'),[-10,-9],.10)
r=I['rocca'];corde(r+.4,fine('rocca'),[-10,-3,2,4,9],.13);i=0
while .3+i*.62<DUR['rocca']-.3:put(eff,r+.3+i*.62,fruscio(.04,1800,6000),.16 if i%4 else .24);i+=1
f=I['fila'];G=(DUR['fila']-1.9)/2;S={1:-10,3:-5,4:-3,5:2,8:4}
for g,(n,L) in enumerate([(4,[8,5]),(1,[8,5,4,3])]):
    put(mus,f+1+g*G,corda(S[n],1.8),.20)
    for j,x in enumerate(L):put(eff,f+1+g*G+(.18+j*.5/len(L))*G,fruscio(.22,100,600),.35);put(mus,f+1+g*G+(.18+j*.5/len(L))*G,corda(S[x],.8),.10)
    put(eff,f+1+g*G+.94*G,fruscio(.12,80,450),.55)
for i,x in enumerate([-10,-5,-3,2,4]):put(mus,fine('fila')-.9+i*.15,corda(x,1.4),.13)
corde(I['punto']+.2,fine('punto'),[-3],.13)
corde(I['legge']+.3,fine('legge'),[-10,-15,-9,-10],.12)
corde(I['regola']+.3,fine('regola'),[-5,-9],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
