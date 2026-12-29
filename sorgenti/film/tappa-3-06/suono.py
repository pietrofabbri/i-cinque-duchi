import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Ogni domanda e' una nota piu' alta e piu' corta, dieci in tutto.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['guanti'];a=PA['alfonso0'];corde(c+.3,c+a[1]+.2,VAL[:3],.12)
for i in range(3):put(eff,c+a[1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(c+PA['lettore0'][1]+.2,fine('guanti'),[-10,-9],.10)
b=I['bosco'];corde(b+.4,fine('bosco'),[-10,-3,4,2,9],.12)
for i in range(4):put(eff,b+i*2.8,fruscio(3.0,900,4500),.07)
s=I['mille'];s0=PA['platone1'][0]+1.6;G=(DUR['mille']-s0-1)/10
for i,n in enumerate([-15,-10,-8,-5,-3,0,2,4,7,9]):put(mus,s+s0+i*G,corda(n,1.6-.1*i),.17);put(eff,s+s0+(i+.5)*G,fruscio(.16,300,1800),.22)
m=I['mischiati'];put(eff,m+PA['lettore1'][0]-.3,fruscio(.7,900,5000),.25)
for i,n in enumerate([-3,-9,0,-14,4]):put(mus,m+.3+i*.33,corda(n,.8),.11)
corde(m+PA['lettore1'][1]+.3,fine('mischiati'),[-10,-15],.10)
corde(I['fila']+.3,fine('fila'),[-10,-5,-3],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
