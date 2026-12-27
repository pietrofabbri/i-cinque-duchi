import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Due note sole: il vero in alto (9), il falso in basso (-3). In mezzo non c'e' niente.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['porta']
for i in range(4):put(eff,c+.1+i*2.6,fruscio(2.6,300,1700),.13)
corde(c+.6,fine('porta'),[-10,-3,2,-10,-3],.12);passi(c+1.0,c+PA['parmenide0'][0]-.4,.42,.14)
g=I['guerre'];put(mus,g+PA['lettore0'][0],corda(-3,2),.22);put(mus,g+PA['lettore1'][0],corda(-3,2),.18);corde(g+PA['lettore1'][1]+.5,fine('guerre'),[-10,-7],.10)
l=I['lampada'];i=0
while i*1.7<DUR['lampada']-.3:put(mus,l+i*1.7+.02,corda(-3 if i%2 else 9,1.6),.18);put(eff,l+i*1.7,fruscio(.08,900,4000),.25);i+=1
d=I['domande'];put(mus,d+PA['lettore2'][0],corda(9,2.2),.22);put(mus,d+PA['lettore3'][0],corda(-3,2.2),.22);corde(d+.2,d+PA['lettore2'][0],[-10],.10)
corde(I['bella']+.3,fine('bella'),[-10,-3,3,5],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
