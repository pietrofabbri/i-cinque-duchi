import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note) e poi un tre che si ripete: la stessa nota, sempre piu' piano, senza chiudere.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
f=I['foglio'];corde(f+.3,f+PA['alfonso0'][1],VAL[:3],.12)
for i in range(3):put(eff,f+PA['alfonso0'][1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,f+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(f+PA['lettore0'][1]+.2,fine('foglio'),[-9,-10],.10)
t=I['torre'];corde(t+.4,fine('torre'),[-15,-3,2,5,9],.12)
for i in range(4):put(eff,t+i*3,fruscio(3.2,150,700),.08)
z=I['terzo'];a,b=PA['lettore1']
for i in range(12):put(mus,z+a+.7+i*(b-a-.5)/5,corda(4,1.6),.20*.86**i)
d=I['decimo'];n=0
while .5+n*.42<DUR['decimo']-1.2:put(mus,d+.5+n*.42,corda([2,2,9,9][n%4],.9),.10);n+=1
put(eff,fine('decimo')-1.3,fruscio(.12,900,5000),.45)
c=I['calendario'];corde(c+.4,c+PA['copernico1'][1],[-10,-9],.13);s=PA['copernico1'][1]+.5
for i in range(10):put(mus,c+s+.8+i*(DUR['calendario']-s-1.6)/10,corda(9-i,1.0),.13)
corde(I['quanto']+.4,fine('quanto'),[-10,-5,-3],.11)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
